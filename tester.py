# Imports
import subprocess
import os

# Vars
testFolder = "test-files/"
totalPasses = 0
totalFails = 0
totalPercentageSmaller = 0

# Get List of every file in folder
fileNames = os.listdir(testFolder[:-1])

# Check that there is files in the folder
if len(fileNames) <= 0 :
    print("There is no files to test")
    quit()

# Go through all the files and run main.py 
for i in range(len(fileNames)):
    rnoteFile = fileNames[i][:-6]
    print(f"Testing {rnoteFile}...")
    try: 
        result = subprocess.run(
            [
                "python",
                "main.py",
                testFolder + rnoteFile,
                "-t"
            ], 
            capture_output=True, 
            text=True, 
            check=True
        )
    except subprocess.CalledProcessError as e:
        print(f"Command failed with exit code {e.returncode}")
        print(f"Error output: {e.stderr}")

    except FileNotFoundError:
        print("Command not found. Check that it is installed and in your PATH.")

    except subprocess.TimeoutExpired as e:
        print(f"Command timed out after {e.timeout} seconds")

    if result.stdout[result.stdout.find("check:") + 7:][:1] == "P":
        rnoteCheckPassed = True
    else:
        rnoteCheckPassed = False

    if result.stdout[result.stdout.find("visual check:")+19:][:1] == "P":
        visualCheckPassed = True
    else:
        visualCheckPassed = False

    percentSmaller = float(result.stdout[result.stdout.find("smaller:") + 9:])

    if rnoteCheckPassed and visualCheckPassed:
        totalPasses += 1
    else:
        totalFails += 1

    totalPercentageSmaller += percentSmaller

    if os.path.exists(f"{testFolder + rnoteFile}-smaller.rnote"):
        os.remove(f"{testFolder + rnoteFile}-smaller.rnote")
    else:
        print(f"Cannot remove {rnoteFile}-smaller.rnote")

averagePercentageSmaller = totalPercentageSmaller / len(fileNames)

print("=================================")
print(f"Total passed test: {totalPasses}")
print(f"Total failed test: {totalFails}")
print(f"Average percentage smaller: {averagePercentageSmaller}%")
