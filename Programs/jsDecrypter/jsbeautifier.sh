if [ $# -ne 1 ]; then
    echo "Requires filename/directory"
    exit -1;
fi

EXECPATH="$(dirname $0)"
CURRENTPATH=`pwd`
python3 "$EXECPATH/main.py" "$CURRENTPATH/$@"