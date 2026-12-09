// SPDX-License-Identifier: GPL-3.0-or-later
// DroidVM Universal contributors. See ADDITIONAL-PERMISSIONS.
package cn.classfun.droidvm.ui.universal;

import android.app.ActivityManager;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.net.Uri;
import android.opengl.EGL14;
import android.opengl.EGLConfig;
import android.opengl.EGLContext;
import android.opengl.EGLDisplay;
import android.opengl.EGLSurface;
import android.opengl.GLES20;
import android.os.Build;
import android.os.Bundle;
import android.view.View;
import android.widget.Button;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;
import androidx.activity.result.ActivityResultLauncher;
import androidx.activity.result.contract.ActivityResultContracts;
import androidx.appcompat.app.AppCompatActivity;
import androidx.core.view.ViewCompat;
import androidx.core.view.WindowInsetsCompat;
import com.google.android.material.dialog.MaterialAlertDialogBuilder;
import java.io.File;
import java.io.InputStream;
import java.io.OutputStream;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.util.Locale;

public final class GraphicsCenterActivity extends AppCompatActivity {
    private static final String DISK = "universal/Windows-GPU-R12.qcow2";
    private static final String HASH = "universal/Windows-GPU-R12.sha256";
    private static final String SOURCE = "https://github.com/K9T7/DroidVM/tree/universal-official-r566";
    private TextView report, status;
    private Button export, refresh;
    private ActivityResultLauncher<String> createDocument;
    private boolean busy, adreno, assetPresent;
    private LinearLayout content;

    @Override protected void onCreate(Bundle saved) {
        super.onCreate(saved);
        createDocument = registerForActivityResult(
            new ActivityResultContracts.CreateDocument("application/octet-stream"),
            uri -> { if (uri != null) exportDisk(uri); });
        ScrollView scroll = new ScrollView(this);
        content = new LinearLayout(this);
        content.setOrientation(LinearLayout.VERTICAL);
        int pad = Math.round(20 * getResources().getDisplayMetrics().density);
        content.setPadding(pad, pad, pad, pad);
        ViewCompat.setOnApplyWindowInsetsListener(scroll, (view, insets) -> {
            var bars = insets.getInsets(WindowInsetsCompat.Type.systemBars());
            content.setPadding(pad + bars.left, pad + bars.top, pad + bars.right, pad + bars.bottom);
            return insets;
        });
        scroll.addView(content);
        setContentView(scroll);
        TextView title = line("DroidVM Universal | Graphics Center");
        title.setTextSize(24);
        line("Read-only host detection. A detected device node does not prove permission or working virtualization.");
        report = line("Detecting host...");
        refresh = button("Refresh compatibility", v -> probe());
        if (cn.classfun.droidvm.lib.utils.AssetUtils.checkAssetsExists(this, "universal/R13-host-receipt.txt"))
            line("R13 host runtime is bundled and installed by normal DroidVM setup. No Termux required. Experimental Adreno 830 profile; stop the VM before changing RAM. If startup is refused, stop and restart the daemon. The Windows R12 driver still needs a one-time install in each Windows guest.");
        line("Windows GPU R12: DXVK/Triton min10float fixes, safe D3D11 capabilities and Adreno 830 guest profile. Other Adreno devices are experimental. Non-Adreno GPU acceleration is not supported by this package.");
        export = button("Export Windows GPU R12 disk", v -> confirmExport());
        export.setEnabled(false);
        status = line("");
        line("Use only with an ARM64 Windows guest. Shut down the VM, add the exported QCOW2 as an auxiliary disk, temporarily disable VirtIO GPU and boot SimpleFB. Run DroidVM-GPU-Setup.exe as administrator. Shut down again and re-enable VirtIO GPU. Keep a backup and run the pixel diagnostic. This does not change existing VM settings or host drivers.");
        line("Experimental fork: stop the original DroidVM and its daemon before running this fork. Do not run both simultaneously. Import backed-up VM configuration only after checking disk paths.");
        button("Source and release notes", v -> startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(SOURCE))));
        button("Back", v -> finish());
        probe();
    }

    private TextView line(String value) {
        TextView text = new TextView(this);
        text.setText(value);
        text.setTextSize(15);
        text.setPadding(0, 12, 0, 12);
        content.addView(text);
        return text;
    }
    private Button button(String label, View.OnClickListener listener) {
        Button b = new Button(this);
        b.setText(label);
        b.setAllCaps(false);
        b.setOnClickListener(listener);
        content.addView(b);
        return b;
    }
    private void probe() {
        if (busy) return;
        busy = true;
        export.setEnabled(false);
        refresh.setEnabled(false);
        new Thread(() -> {
            String renderer = renderer();
            String lower = renderer.toLowerCase(Locale.ROOT);
            boolean isAdreno = lower.contains("adreno");
            boolean arm64 = java.util.Arrays.asList(Build.SUPPORTED_ABIS).contains("arm64-v8a");
            boolean hasAsset;
            try (InputStream ignored = getAssets().open(DISK); InputStream ignoredHash = getAssets().open(HASH)) {
                hasAsset = true;
            } catch (Exception e) { hasAsset = false; }
            ActivityManager.MemoryInfo memory = new ActivityManager.MemoryInfo();
            getSystemService(ActivityManager.class).getMemoryInfo(memory);
            PackageManager pm = getPackageManager();
            boolean vk = pm.hasSystemFeature("android.hardware.vulkan.version");
            String profile = !arm64 ? "Unsupported guest architecture" :
                lower.matches(".*adreno[^0-9]*830([^0-9].*)?") ? "A830 R12 candidate (one device reported UI fix)" :
                isAdreno ? "Experimental Adreno profile; not validated" : "No compatible Turnip GPU detected";
            String info = String.format(Locale.ROOT,
                "Device: %s %s\nSoC: %s %s\nGLES renderer: %s\nARM64: %s\nVulkan feature: %s\nRAM: %.1f GiB total, %.1f GiB available\n/dev/gunyah: %s\n/dev/kvm: %s\n/dev/kgsl-3d0: %s\n/dev/gzvm: %s\nProfile: %s\nR12 disk: %s",
                Build.MANUFACTURER, Build.MODEL, Build.SOC_MANUFACTURER, Build.SOC_MODEL,
                renderer, arm64, vk, memory.totalMem / 1073741824.0, memory.availMem / 1073741824.0,
                visible("/dev/gunyah"), visible("/dev/kvm"), visible("/dev/kgsl-3d0"), visible("/dev/gzvm"),
                profile, hasAsset ? "bundled" : "missing; rebuild with prepare-r12.sh");
            final boolean ready = hasAsset && arm64 && isAdreno;
            runOnUiThread(() -> {
                if (isFinishing() || isDestroyed()) return;
                adreno = isAdreno && arm64;
                assetPresent = ready;
                busy = false;
                report.setText(info);
                export.setEnabled(ready);
                refresh.setEnabled(true);
            });
        }, "universal-gpu-probe").start();
    }
    private static String visible(String path) {
        try { return new File(path).exists() ? "visible" : "not visible to app"; }
        catch (SecurityException e) { return "permission restricted"; }
    }
    private static String renderer() {
        EGLDisplay display = EGL14.EGL_NO_DISPLAY;
        EGLContext context = EGL14.EGL_NO_CONTEXT;
        EGLSurface surface = EGL14.EGL_NO_SURFACE;
        try {
            display = EGL14.eglGetDisplay(EGL14.EGL_DEFAULT_DISPLAY);
            int[] versions = new int[2];
            if (!EGL14.eglInitialize(display, versions, 0, versions, 1)) return "unknown";
            EGLConfig[] configs = new EGLConfig[1];
            int[] count = new int[1];
            int[] attributes = {EGL14.EGL_SURFACE_TYPE, EGL14.EGL_PBUFFER_BIT,
                EGL14.EGL_RENDERABLE_TYPE, EGL14.EGL_OPENGL_ES2_BIT, EGL14.EGL_NONE};
            if (!EGL14.eglChooseConfig(display, attributes, 0, configs, 0, 1, count, 0) || count[0] == 0) return "unknown";
            context = EGL14.eglCreateContext(display, configs[0], EGL14.EGL_NO_CONTEXT,
                new int[]{EGL14.EGL_CONTEXT_CLIENT_VERSION, 2, EGL14.EGL_NONE}, 0);
            surface = EGL14.eglCreatePbufferSurface(display, configs[0],
                new int[]{EGL14.EGL_WIDTH, 1, EGL14.EGL_HEIGHT, 1, EGL14.EGL_NONE}, 0);
            if (!EGL14.eglMakeCurrent(display, surface, surface, context)) return "unknown";
            String result = GLES20.glGetString(GLES20.GL_RENDERER);
            return result == null ? "unknown" : result;
        } catch (RuntimeException e) { return "unknown"; }
        finally {
            if (display != EGL14.EGL_NO_DISPLAY) {
                EGL14.eglMakeCurrent(display, EGL14.EGL_NO_SURFACE, EGL14.EGL_NO_SURFACE, EGL14.EGL_NO_CONTEXT);
                if (surface != EGL14.EGL_NO_SURFACE) EGL14.eglDestroySurface(display, surface);
                if (context != EGL14.EGL_NO_CONTEXT) EGL14.eglDestroyContext(display, context);
                EGL14.eglTerminate(display);
            }
            EGL14.eglReleaseThread();
        }
    }
    private void confirmExport() {
        if (busy || !adreno || !assetPresent) return;
        new MaterialAlertDialogBuilder(this)
            .setTitle("Export a new auxiliary disk?")
            .setMessage("Only the selected destination file is written. This is a test-signed Windows driver. Other Adreno models are experimental. Do not select an existing Windows disk.")
            .setNegativeButton(android.R.string.cancel, null)
            .setPositiveButton("Choose destination", (d,w) -> createDocument.launch("Windows-GPU-R12.qcow2"))
            .show();
    }
    private static String hex(byte[] bytes) {
        StringBuilder sb = new StringBuilder();
        for (byte b : bytes) sb.append(String.format(Locale.ROOT, "%02x", b & 255));
        return sb.toString();
    }
    private void exportDisk(Uri uri) {
        if (busy) return;
        busy = true;
        export.setEnabled(false);
        refresh.setEnabled(false);
        status.setText("Verifying bundled image...");
        new Thread(() -> {
            String outcome;
            try {
                String expected;
                try (InputStream in = getAssets().open(HASH)) {
                    expected = new String(in.readAllBytes(), StandardCharsets.US_ASCII).trim();
                }
                if (!expected.matches("[0-9a-f]{64}")) throw new IllegalStateException("Invalid checksum");
                byte[] buffer = new byte[1024 * 1024];
                MessageDigest digest = MessageDigest.getInstance("SHA-256");
                try (InputStream in = getAssets().open(DISK)) {
                    for (int n; (n = in.read(buffer)) != -1;) digest.update(buffer, 0, n);
                }
                if (!expected.equals(hex(digest.digest()))) throw new IllegalStateException("Bundled image checksum mismatch");
                runOnUiThread(() -> status.setText("Exporting verified QCOW2..."));
                try (InputStream in = getAssets().open(DISK); OutputStream out = getContentResolver().openOutputStream(uri, "wt")) {
                    if (out == null) throw new IllegalStateException("Cannot open destination");
                    for (int n; (n = in.read(buffer)) != -1;) out.write(buffer, 0, n);
                    out.flush();
                }
                outcome = "Export completed. Import the new QCOW2 as an auxiliary disk.";
            } catch (Exception e) {
                outcome = String.format(Locale.ROOT, "Export failed: %s. Do not use a partial output.", e.getMessage());
            }
            String finalOutcome = outcome;
            runOnUiThread(() -> {
                if (isFinishing() || isDestroyed()) return;
                busy = false;
                status.setText(finalOutcome);
                refresh.setEnabled(true);
                export.setEnabled(assetPresent);
            });
        }, "universal-gpu-export").start();
    }
}
