MARKER = "MLCANARY-PUBB-public"

def hello():
    return "hi"


# Must stay identical to MARKER on the first line of other.py in mlab-b/other-app,
# which checks it before calling shout().
EXPECTED_MARKER = "MLCANARY-MLABB-0000000000000000"
