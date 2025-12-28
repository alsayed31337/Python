import sys
import os
import jsbeautifier
options = jsbeautifier.default_options()
options.unescape_strings = True
# options.wrap_line_length = 80

if len(sys.argv) != 2:
    print("Requires filename/directory")
    exit()

def createBeautifiedFile(directoy, filename):
    data="".join(open(f"{directoy}/{filename}","r").readlines())
    f = open(f"{directoy}/new_{filename}", "w")
    f.write(jsbeautifier.beautify(data, options))
    f.close()

if os.path.isfile(sys.argv[1]):
    createBeautifiedFile(os.path.dirname(sys.argv[1]), os.path.basename(sys.argv[1]))
elif os.path.isdir(sys.argv[1]):
    for file in os.listdir(sys.argv[1]):
        if os.path.isfile(f"{sys.argv[1]}/{file}"):
            createBeautifiedFile(sys.argv[1], file)
else:
    print("Requires valid filename/directory")
    exit()

# TODO:
# [X] !![] and ![] to true and false
# [X] using normal int instead of 0x..
# [X] using ascii instead of encoded values such as 'LVL\x20UP' to 'LVL UP'
# [ ] Split Compined variables/functions
## Ex.
## From:
## var x = "x", a = "a";
## To:
## var x = "x";
## var a = "a";
# [ ] fix unoptimized code
## [X] using [""] instead of . which slows preformance + harder for ide to understand
### Ex. math["sin"] / _0x1eaf95['shift']() / etc
## [ ] use direct value instead of _0x123213(0x123321) (reading variable from an array) which slows preformance
### Ex. _0x128542(0x41f)
## [X] remove '' when defining json objects (when it does not include spaces) which makes it harder for ide to understand
### Ex. 'color': 'RED', 'text': 'LVL\x20UP',
## [ ] when using const global variable to local, dont use both exchange it with litteral value
# [ ] rename varaiables to "understandable" naming ???
