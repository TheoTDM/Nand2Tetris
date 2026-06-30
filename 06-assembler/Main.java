import java.util.Scanner;
import java.io.File;
import java.lang.StringBuilder;
import java.io.BufferedWriter;
import java.io.FileWriter;
import java.io.IOException;


public class Main {
    public static void main(String[] args) throws IOException {
        // Scanner scanner = new Scanner(System.in);
        // System.out.print("Enter a sentence: ");
        // String file_path = scanner.nextLine();
        String file_path = args[0]; 
        File asm_file = new File(file_path);
        Parser parser = new Parser(asm_file);
        
        // Construct symbolTable 
        SymbolTable symbolTable = new SymbolTable();
        int key_value = 16;
        // Create new Hack file
        StringBuilder hack_file_name = new StringBuilder(file_path.substring(0, file_path.length() - 4));
        hack_file_name.append(".hack");
        File hack_file = new File(hack_file_name.toString()); 
        
        // First pass for L_INSTRUCTIONS
        firstPass(parser, symbolTable);
        
        // Prepare for second pass
        Parser parser1 = new Parser(asm_file);
        
        // Open file writer
        try (BufferedWriter file_writer = new BufferedWriter(new FileWriter(hack_file))) {
            // Second pass for A_INSTRUCTION & C_INSTRUCTION
            secondPass(parser1, symbolTable, file_writer);
            
            // Create the actual file
            hack_file.createNewFile();
        }
        
        // scanner.close();
    }
    
    // First pass - L instructions
    public static void firstPass(Parser parser, SymbolTable symbolTable) {
        int line_num = 0;
        while (parser.hasMoreLines()) {
            parser.advance();
            
            if (parser.instructionType().equals("L_INSTRUCTION")) {
                String label = parser.symbol();
                if (!symbolTable.contains(label)) {
                    symbolTable.addEntry(label, line_num);
                    System.out.println("Label added: " + label + " at line " + line_num);
                }
            } else {
                line_num++;  // Only increment on actual instructions
            }
        }
    }
    
    
    
    // Second pass - A and C instrucions
    public static void secondPass(Parser parser, SymbolTable symbolTable, BufferedWriter file_writer) throws IOException {
        int key_value = 16; // Start at address 16 for variables
        String binary_str = ""; 
        
        while (parser.hasMoreLines()) {
            boolean empty_line = true;  
            parser.advance();  
            StringBuilder temp_str = new StringBuilder();  
            String instruction = parser.instructionType();  
    
            // A_INSTRUCTION Processing
            if (instruction.equals("A_INSTRUCTION")) {
                empty_line = false;  
                String symbol = parser.symbol();  
                int address;  
    
                try {
                    // If the symbol is an int
                    address = Integer.parseInt(symbol);  
                } catch (NumberFormatException e) {
                    // If not bring address from the symbol table
                    if (!symbolTable.contains(symbol)) {
                        // If the symbol doesn't exist, add it to the symbol table
                        System.out.println("Adding new symbol: " + symbol + " at address " + key_value);
                        symbolTable.addEntry(symbol, key_value);
                        key_value++;  // Increment the address 
                    }
                    address = symbolTable.getAddress(symbol);  
                }
    
                // 16-bit binary string
                binary_str = String.format("%16s", Integer.toBinaryString(address)).replace(' ', '0');
                System.out.println("Resolved " + symbol + " to binary: " + binary_str);
            }
            
            // C_INSTRUCTION Processing
            else if (instruction.contains("C_INSTRUCTION")) {
                empty_line = false;  
                // Translate to binary
                String dest = Code.dest(parser.dest());
                String comp = Code.comp(parser.comp());
                String jump = Code.jump(parser.jump());
    
                // Construct 111 + comp + dest + jump
                temp_str.append("111");  
                temp_str.append(comp);  
                temp_str.append(dest);  
                temp_str.append(jump);  
                binary_str = temp_str.toString();
            }
    
            // Write to the output file
            if (!empty_line) {
                file_writer.write(binary_str);
                file_writer.newLine();
            }
        }
    }
    
    
}