def reset_cpu():
    # Αδειάζει τη RAM πριν από την εκτέλεση ενός προγράμματος.
    global ram
    ram = {} 
    
def load_program(program_bytes, start_address=0):
    # Φορτώνει ένα byte του προγράμματος στη θέση της RAM που ορίζεται.
        ram.update({start_address:program_bytes})  

def fetch():
    # Διαβάζει δύο bytes από τη RAM, τα συνδυάζει στον IR ως μία εντολή
    # και αυξάνει τον PC κατά 2 για να δείχνει στην επόμενη εντολή.
    address = registers["PC"]
    b1 = hex(ram[address])[2:].upper()
    b2 = hex(ram[address+1])[2:].upper()
    if len(b1)==1 and len(b2)==1:
       registers["IR"] ="0"+b1+"0"+b2
    elif len(b1)==1:
       registers["IR"] = "0"+b1 + b2
    elif len(b2)==1:
       registers["IR"] = b1 + "0"+b2
    else:
        registers["IR"] = b1+b2
    registers["PC"] +=2  

def decode(instruction):
    # Χωρίζει την εντολή στα δύο βασικά της μέρη:
    # τον κωδικό λειτουργίας (opcode) και τα ορίσματα (operands).
     return instruction[0],instruction[1:4]
    
def execute(opcode, operands):
    # Εκτελεί την εντολή σύμφωνα με τον κωδικό λειτουργίας της,
    # αλλάζοντας τους καταχωρητές ή τη RAM.
    global registers
    global ram
    if opcode=="1":
         R = operands[0]
         X = operands[1]
         Y = operands[2]
         if R!="0":
            registers["R"+R] = ram[int(X+Y, 16)]
         
    elif opcode=="2":
         R = operands[0]
         A = operands[1]
         B = operands[2]
         if R!="0":
            registers["R"+R] = int(A+B, 16)
    elif opcode=="3":
         R = operands[0]
         X = operands[1]
         Y = operands[2]
         ram[int(X+Y, 16)] = registers["R"+R]
    if opcode == "4":
        R = operands[1]
        S = operands[2]
        if S!="0":
            registers["R"+S] = registers["R"+R]
    if opcode=="5":
        R = operands[0]
        S = operands[1]
        T = operands[2]
        if R!="0":
            registers["R"+R] = registers["R"+S]+registers["R"+T]
    elif opcode =="6":
        R = operands[0]
        S = operands[1]
        T = operands[2]
        if R!="0":
            if registers["R"+S] - registers["R"+T]>=0:
                registers["R"+S] = registers["R"+S] - registers["R"+T]
            else: 
                registers["R"+S] = 0
            registers["R"+R] = registers["R"+S]
    elif opcode == "B":
        R = operands[0]
        X = operands[1]
        Y = operands[2]
        if registers["R"+R] == registers["R0"] :
            registers["PC"] = int(X + Y,16)
    elif opcode== "C":
         pass
      
def memory_dump():
    # Εμφανίζει όλες τις θέσεις της RAM, από 0x00 έως 0xFF,
    # σε μορφή πίνακα με 16 bytes σε κάθε γραμμή.
    for i in range(0,256):
        x=(ram.get(i))
        if i % 16==0 and i!=0:
                    print()
        if x==None:
            print("00",end="  ")
        else:
            if x//10==0 or len(hex(x))==3:
                if hex(x)=="0xc":    
                    print((hex(x)[2:].upper()) + "0" ,end="  ")
                else:
                    print("0"+hex(x)[2:].upper(),end="  ")
            else:
                print(hex(x)[2:].upper(),end="  ")

def run_simulator():    
    # Επαναλαμβάνει τους κύκλους Fetch–Decode–Execute,
    # εμφανίζοντας την κατάσταση του επεξεργαστή σε κάθε κύκλο,
    # μέχρι να συναντήσει την εντολή τερματισμού C000.
    n=1
    while registers["IR"]!="C000":
        fetch()
        opc, opr=decode(registers["IR"])
        execute(opc,opr)
        print(f"Cycle number: {n}, PC: {registers["PC"]}, IR: {registers["IR"]}") 
        for i,y in registers.items():
            if y!=0 and i!="IR" and i!="PC":
                print(f"{i}: {y}",end="| ")
        print()
        n+=1
    return
# Αρχικοποίηση της RAM με δύο αρχικές τιμές.
ram = {0x00: 0xC0,
       0xFF: 0x12 }
# Δημιουργία των 16 καταχωρητών γενικής χρήσης και των PC και IR.
registers = {
    "R0": 0x00,
    "R1": 0x00,
    "R2": 0x00,
    "R3": 0x00,
    "R4": 0x00,
    "R5": 0x00,
    "R6": 0x00,
    "R7": 0x00,
    "R8": 0x00,
    "R9": 0x00,
    "RA": 0x00,
    "RB": 0x00,
    "RC": 0x00,
    "RD": 0x00,
    "RE": 0x00,
    "RF": 0x00,
    "PC": 0x00,
    "IR": ""    
}
# Καθαρισμός της RAM πριν από τη φόρτωση του προγράμματος.
reset_cpu()

# load_program(0x15,0x00)
# load_program(0x08,0x01)
# load_program(0x26,0x02)
# load_program(0xFF,0x03)
# load_program(0x6E,0x04)
# load_program(0x65,0x05)
# load_program(0xC0,0x06)
# load_program(0x00,0x07)
# load_program(0x99,0x08)

#scenario 1

load_program(0x21,0x00)
load_program(0x04,0x01)
load_program(0x22,0x02)
load_program(0x03,0x03)
load_program(0x23,0x04)
load_program(0x03,0x05)
load_program(0x24,0x06)
load_program(0x01,0x07)
load_program(0x56,0x08)
load_program(0x16,0x09)
load_program(0x65,0x0A)
load_program(0x34,0x0B)
load_program(0xB5,0x0C)
load_program(0x10,0x0D)
load_program(0xB0,0x0E)
load_program(0x08,0x0F)
load_program(0x36,0x10)
load_program(0x60,0x11)
load_program(0xC0,0x12)
load_program(0x00,0x13)
run_simulator()
memory_dump()
# scenario 2
# load_program(0x07,0x70)
# load_program(0x13,0x71)
# load_program(0x11,0x00)
# load_program(0x70,0x01)
# load_program(0x22,0x02)
# load_program(0x71,0x03)
# load_program(0x63,0x04)
# load_program(0x12,0x05)
# load_program(0x14,0x06)
# load_program(0x80,0x07)
# load_program(0xB4,0x08)
# load_program(0x12,0x09)
# load_program(0x34,0x0A)
# load_program(0x72,0x0B)
# load_program(0xB0,0x0C)
# load_program(0x0E,0x0D)
# load_program(0x34,0x12)
# load_program(0x72,0x13)
# load_program(0xC0,0x0E)
# load_program(0x00,0x0F)

# Εκκίνηση της προσομοίωσης του επεξεργαστή.

# Εμφάνιση της τελικής κατάστασης της ram.
