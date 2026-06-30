import sys
import os
import CompilationEngine

class CompilationEngine:

    def main():
        # Check if the folder path is provided as an argument
        if len(sys.argv) < 2:
            print("Usage: python script.py <folder-path>")
            sys.exit(1)

        # Get the folder path from command-line arguments
        inputFilepath = sys.argv[1]

        # Verify the folder exists
        if not os.path.isdir(inputFilepath):
            print(f"Error: The folder '{inputFilepath}' does not exist.")
            sys.exit(1)

        # Process all .jack files in the folder
        for fileName in os.listdir(inputFilepath):
            if fileName.lower().endswith(".jack"):
                inputFile = os.path.join(inputFilepath, fileName)
                outputFile = os.path.join(inputFilepath, fileName[:-5])  # Remove .jack extension
                compEngine = CompilationEngine.CompilationEngine(inputFile, outputFile)

    if __name__ == "__main__":
        main()