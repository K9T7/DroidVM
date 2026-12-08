#!/system/bin/sh

REAL=/data/data/cn.classfun.droidvm/usr/bin/crosvm-v3-real

n=$#

while [ "$n" -gt 0 ]; do
    a=$1
    shift
    n=$((n-1))

    case "$a" in
        --input)
            if [ "$n" -gt 0 ]; then
                case "$1" in
                    stylus|stylus\[*)
                        shift
                        n=$((n-1))
                        echo "GPU-V3: stylus ignorado" >&2
                        continue
                        ;;
                esac
            fi
            ;;
        --input=stylus|--input=stylus\[*)
            echo "GPU-V3: stylus ignorado" >&2
            continue
            ;;
    esac

    set -- "$@" "$a"
done

exec "$REAL" "$@"
