import java.io.File;
import java.io.FileNotFoundException;
import java.util.Scanner;

public class Parser {
    private Scanner scanner;
    private String currentInstruction;

    public Parser(File file) throws FileNotFoundException{
        if(file.exists()){
            scanner = new Scanner(file);
        }
    }

    public Boolean hasMoreLines(){
        return scanner.hasNextLine();
    }

    public void advance() {
        do {
            if (!scanner.hasNextLine()) {
                currentInstruction = null;
                return;
            }
            currentInstruction = scanner.nextLine().trim();
        } while (currentInstruction.isEmpty() || currentInstruction.startsWith("//"));
    }
    
    
    public String instructionType(){
        if(currentInstruction.contains("@"))
            return "A_INSTRUCTION";
        else if(currentInstruction.contains("("))
            return "L_INSTRUCTION";
        else if(currentInstruction.contains(";") || currentInstruction.contains("="))
            return "C_INSTRUCTION";
        else 
            return "null";
    }

    public String symbol() {
        if (instructionType().equals("A_INSTRUCTION")) {
            String sym = currentInstruction.substring(currentInstruction.indexOf("@") + 1).trim();
            System.out.println("Symbol extracted: " + sym);  
            return sym;
        } else if (instructionType().equals("L_INSTRUCTION")) {
            String label = currentInstruction.substring(1, currentInstruction.length() - 1).trim();
            System.out.println("Label extracted: " + label);  
            return label;
        }
        return null;
    }
    
    
    public String dest(){
        if(instructionType().equals("C_INSTRUCTION") && currentInstruction.contains("=")){
            return currentInstruction.substring(0, currentInstruction.indexOf("="));
        }
        return null;
    }

    public String comp() {
        if (instructionType().equals("C_INSTRUCTION")) {
            if (currentInstruction.contains("=")) {
                String compPart = currentInstruction.substring(currentInstruction.indexOf("=") + 1);
                if (compPart.contains(";")) {
                    return compPart.substring(0, compPart.indexOf(";"));
                }
                return compPart;
            } else if (currentInstruction.contains(";")) {
                return currentInstruction.substring(0, currentInstruction.indexOf(";"));
            }
        }
        return null;
    }

    public String jump(){
        if(instructionType().equals("C_INSTRUCTION") && currentInstruction.contains(";")){
            return currentInstruction.substring(currentInstruction.indexOf(";") + 1);
        }
        return null;
    }


    @Override
    public String toString() {
        return currentInstruction;
    }
}
