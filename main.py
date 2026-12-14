# imports
import gzip
import json
import os
import sys

import verify

# Parsing commandline arguments
if len(sys.argv) > 3:
    print("Too many arguments passed")
    quit()
else:
    if ".rnote" in sys.argv[1][-6:]:
        inputFileName = sys.argv[1][:-6]
    else:
        inputFileName = sys.argv[1]
    
    testMode = False
    silentMode = False
    if len(sys.argv) > 2:
        if sys.argv[2] == "-t":
            testMode = True
        elif sys.argv[2] == "-s":
            silentMode = True

# Decompress the file
with gzip.open(inputFileName + ".rnote", "rb") as f:
    fileContent = f.read()

# Cuts fileContent to be a pure string
jsonString = str(fileContent)[2:][:-1]

# Converts string to dicitionary
jsonDecomp = json.loads(jsonString)
strokes = jsonDecomp["data"]["engine_snapshot"]["stroke_components"][1:]

for i in range(len(strokes)):
    # List of every segment
    if strokes[i]["value"] is None or "brushstroke" not in strokes[i]["value"]:
        continue

    segmentList = strokes[i]["value"]["brushstroke"]["path"]["segments"]

    # Remove segment if pressure is too low
    for j in range(len(segmentList) - 1, -1, -1):
        if (
            "lineto" in segmentList[j]
            and segmentList[j]["lineto"]["end"]["pressure"] < 0.1
        ):
            segmentList.pop(j)
        else:
            break

    # Find duplicated points next to each other
    tempSegmentList = []
    for j in range(len(segmentList) - 1):
        if ("lineto" in segmentList[j]):
            if segmentList[j]["lineto"]["end"]["pos"] != segmentList[j + 1]["lineto"]["end"]["pos"]:
                tempSegmentList.append(j)
            else:
                continue
    segmentList = tempSegmentList

    if (not testMode) and (not silentMode):
        print(f"\rProcessing step {i}/{len(strokes)}...\033[K", end="", flush=True)

# Compresses the file again
with gzip.open(inputFileName + "-smaller.rnote", "wb") as f:
    f.write(json.dumps(jsonDecomp).encode("utf-8"))

# Check what verifications passed
rnoteCheckPass = verify.rnoteVerify(inputFileName)
visualCheckPass = verify.visualTest(inputFileName, testMode or silentMode)

# Check if it is in test mode
if testMode:
    if rnoteCheckPass:
        print("Rnote file check: PASSED")
    else:
        print("Rnote file check: FAILED")
    
    if visualCheckPass:
        print("Visual check: PASSED")
    else:
        print("Visual check: FAILED")
    
    print(f"Percent smaller: {(1 - (os.path.getsize(inputFileName + '-smaller.rnote') / os.path.getsize(inputFileName + '.rnote'))) * 100:.2f}")
elif not silentMode:
    # Rnote Check
    if rnoteCheckPass:
        print("\n[✓] Passed Rnote file verification")
    else:
        print("\n[✗] Failed Rnote file verification")

    # Visual Check
    if visualCheckPass:
        print("\r[✓] No visible difference between the versions\033[K", end="", flush=True)
    else:
        print(
            "\r[✗] Visibile differences between the version, look at diff_page_X.png to see the difference\033[K",
            end="",
            flush=True,
        )

    print(
        f"\nThe smaller file is {(1 - (os.path.getsize(inputFileName + '-smaller.rnote') / os.path.getsize(inputFileName + '.rnote'))) * 100:.2f}% smaller! ({os.path.getsize(inputFileName + '.rnote') - (os.path.getsize(inputFileName + '-smaller.rnote'))} bytes smaller)"
    )