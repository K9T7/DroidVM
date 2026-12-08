# Permanent APK signing

The published v0.1 APK uses a development key. Android requires a matching signing certificate to update an installed package. Switching to a permanent release key may require a one-time, backed-up migration from the development build. Never uninstall an app containing important VM data without an independently verified backup.

## Owner setup

Generate and back up a dedicated signing keystore offline using JDK keytool (do not commit it or send it in chat):

```bash
keytool -genkeypair -keystore droidvm-universal.jks -storetype JKS -alias universal -keyalg RSA -keysize 3072 -validity 10000
```

Choose strong passwords and keep encrypted offline backups. In the repository Actions secrets, set:
- DROIDVM_KEYSTORE_BASE64: base64 of the keystore file.
- DROIDVM_KEYSTORE_PASSWORD: keystore password.
- DROIDVM_KEY_ALIAS: universal (or the chosen alias).
- DROIDVM_KEY_PASSWORD: key password.
- DROIDVM_CERT_SHA256: SHA-256 of the public certificate, 64 lowercase hex characters, no colons. Obtain with `keytool -exportcert -keystore droidvm-universal.jks -alias universal | sha256sum`.

For example, use an authenticated owner shell: `base64 -w0 droidvm-universal.jks | gh secret set DROIDVM_KEYSTORE_BASE64 -R K9T7/DroidVM`. Set passwords interactively with `gh secret set NAME -R K9T7/DroidVM` so they are not recorded in shell history. Never use a publicly known debug key or expose private signing material.

Run the manual **Universal signed build** workflow on universal once all secrets are configured. It builds an unsigned release APK, aligns and signs it in a temporary folder, verifies the public certificate fingerprint and embedded R12 disk, and uploads the signed candidate only after JVM tests pass. It does not replace v0.1 or publish automatically. Review the candidate, test on a backed-up device and promote it as a new version after verification. Keep the same package ID, key and increasing version code for future updates. Protect repository write access and signing workflow changes.

No permanent key has been configured or used in the published v0.1 release.
