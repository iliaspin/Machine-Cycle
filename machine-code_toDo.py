# Απλή προσομοίωση ενός υπολογιστή με βασικές εντολές LOAD, ADD, SUB και STORE
# Η μνήμη περιέχει τις εντολές και τα δεδομένα. Οι καταχωρητές (registers) χρησιμοποιούνται για προσωρινή αποθήκευση τιμών.

# List για την μνήμη, όπου οι πρώτες θέσεις περιέχουν τις εντολές και η τελευταία θέση χρησιμοποιείται για την αποθήκευση του αποτελέσματος.
memory = [
    100, 	# Εντολή: LOAD 100 (Φόρτωσε την τιμή 100)
    200, 	# Εντολή: LOAD 200
    300, 	# Εντολή: ADD
    400,    # Εντολή: SUB
    0,   	# Διεύθυνση για αποθήκευση αποτελέσματος
    0,      # Διεύθυνση για αποθήκευση αποτελέσματος
    0       # Διεύθυνση για αποθήκευση αποτελέσματος
]

# Dictionary για τους καταχωρητές (registers) του υπολογιστή. Περιλαμβάνει R1, R2, R3, IR (Instruction Register) και PC (Program Counter).
registers = {
    "R1": 0,
    "R2": 0,
    "R3": 0,
    "IR": 0, # Καταχωρητής Εντολών
    "PC": 0  # Μετρητής Προγράμματος (δείχνει στο 0)
}

# Ορισμός των βασικών λειτουργιών του υπολογιστή: fetch, decode, execute και store.

# Η λειτουργία fetch φορτώνει την εντολή από τη μνήμη στον καταχωρητή εντολών (IR) και αυξάνει τον μετρητή προγράμματος (PC).
def fetch(): 	
    global registers 	# έχουν δηλωθεί εκτός της function (κυρίως πρόγραμμα)
    	# η μεταβλητή instruction παίρνει την τιμή στη διεύθυνση του PC
    instruction = memory[registers["PC"]]
    registers["IR"] = instruction
    	# προετοιμασία για την επόμενη εντολή (αύξησε τον PC)
    registers["PC"] += 1 
    print(f"FETCH: Loaded instruction {instruction} to IR. PC updated to {registers['PC']}")

# Η λειτουργία decode αποκωδικοποιεί την εντολή που βρίσκεται στον καταχωρητή εντολών (IR) και επιστρέφει την αντίστοιχη λειτουργία.
def decode(): 	
    opcode = registers["IR"]  # εντολή στο IR, ανάλογα με την τιμή, αποκωδικοποίησε στην αντίστοιχη εντολή
    if opcode == 100: 	# αν opcode=100 …
         operation = "LOAD_R1"
         print("DECODE: Decoded operation is LOAD R1.")
         return operation # επίστρεψε το αποτέλεσμα της function στο κυρίως πρόγραμμα
    elif opcode == 200: # αλλιώς αν opcode=200 …
         operation = "LOAD_R2"
         print("DECODE: Decoded operation is LOAD R2.")
         return operation
    elif opcode == 300:
        operation = "ADD_R3"
        print(f"DECODE: Decoded operation is ADD R1, R2 to R3.")
        return operation
    elif opcode == 400:
        operation = "SUB_R3"
        print(f"DECODE: Decoded operation is SUB R2 from R1 to R3.")
        return operation
    else: 	#  αλλιώς, σε οποιαδήποτε άλλη περίπτωση
        print("DECODE: Unknown instruction.")
        return None

# Η λειτουργία execute εκτελεί την εντολή που περιέχεται στην μνήμη. Προσομοιώνει τη λειτουργία της ALU (Arithmetic Logic Unit) του υπολογιστή, εκτελώντας τις βασικές αριθμητικές πράξεις και φορτώνοντας τιμές στους καταχωρητές.
def execute(operation):
    global registers
    if operation == "LOAD_R1":
        # ζητάω από τον χρήστη να εισάγει μια τιμή για το R1
        registers["R1"] = int(input("EXECUTE: Enter a value to load into R1: "))
        print(f"EXECUTE: Loaded value into R1. R1={registers['R1']}")
    elif operation == "LOAD_R2":
        # ζητάω από τον χρήστη να εισάγει μια τιμή για το R2
        registers["R2"] = int(input("EXECUTE: Enter a value to load into R2: "))
        print(f"EXECUTE: Loaded value into R2. R2={registers['R2']}")    
    elif operation == "ADD_R3":
        # Προσθέτει τις τιμές των R1 και R2 και αποθηκεύει το αποτέλεσμα στο R3
        result = registers["R1"] + registers["R2"]
        registers["R3"] = result
        print(f"EXECUTE: Added R1+R2. Result {result} stored in R3.")
    elif operation == "SUB_R3":
        # Αφαιρεί την τιμή του R2 από την τιμή του R1 και αποθηκεύει το αποτέλεσμα στο R3
        result = registers["R1"] - registers["R2"]
        registers["R3"] = result
        print(f"EXECUTE: Subtracted R1-R2. Result {result} stored in R3.")
    else: 	#  αλλιώς, σε οποιαδήποτε άλλη περίπτωση
        print("EXECUTE: Unknown instruction.")
        return None
   
# Η λειτουργία store αποθηκεύει το αποτέλεσμα του R3 στην μνήμη.
def store(target_address=4):
    global memory
    	# Αποθηκεύει το αποτέλεσμα του R3 στην 4η θέση της μνήμης (δείκτης 3)
    memory[target_address] = registers["R3"] 
    print(f"STORE: Result {registers['R3']} stored in memory[{target_address}].")

# ΚΥΚΛΟΣ 1: LOAD R1
print("=== ΚΥΚΛΟΣ 1: LOAD R1 ===")
fetch()
op1 = decode()
execute(op1)
# Δεν χρειάζεται Store σε αυτό το βήμα

# ΚΥΚΛΟΣ 2: LOAD R2
print("=== ΚΥΚΛΟΣ 2: LOAD R2 ===")
fetch()
op2 = decode()
execute(op2)

# ΚΥΚΛΟΣ 3: ADD R3
print("=== ΚΥΚΛΟΣ 3: ADD R3 ===")
fetch()
op3 = decode()
execute(op3)
store(4) # Αποθήκευση του αποτελέσματος του R3 στη μνήμη
print(f"\n MEMORY STATE after ADD:", memory)

# ΚΥΚΛΟΣ 4: SUB R3
print("=== ΚΥΚΛΟΣ 4: SUB R3 ===")
fetch()
op4 = decode()
execute(op4)
store(5) # Αποθήκευση του αποτελέσματος του R3 στη μνήμη
print(f"\n MEMORY STATE after SUB:", memory)

print(f"\n FINAL MEMORY STATE:", memory)

