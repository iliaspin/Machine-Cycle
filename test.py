def memory_dump():
    
    for i in range(0,256):
        x=(ram.get(i))
        if i % 16==0 and i!=0:
                    print()
        if x==None:
            print("00",end="  ")
        else:
            print(hex(x)[2:].upper(),end="  ")
        
        
def reset_cpu():
    global ram
    ram = {}
# ram = { 0x00: "00",
#         0x01: "90",
#         0xFF: "35",
#         0x03: "37"
#         }
ram = {0x00: 0xC0,
       0xF6: 0x12 }
memory_dump()

