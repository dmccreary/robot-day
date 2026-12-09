# main.py runs by itself every time the board is powered on.
#
# It starts the full H-bridge demo, which is in 30-full-demo.py.
# (A file name that starts with a number can't be used with
# "import", so we read the file and run it with exec instead.)
exec(open("30-full-demo.py").read())
