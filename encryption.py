import numpy as np 
import pandas as pd
def cryptographic_encryption(password):
    alphabet='abcdefghijklmnopqrstuvwxyz'
    statement=password
    plaintext=statement.upper().strip()
    # Creating Plaintext list
    plaintextList=[]
    for i,word in enumerate(plaintext):
        if len(word)%3==0:
            pairs=[word[i:i+3] for i in range(0,len(word),3)]
            plaintextList.extend(pairs)
        elif len(word)%3==1:
            word=word+"XZ"
            pairs=[word[i:i+3] for i in range(0,len(word),3)]
            plaintextList.extend(pairs)
        else:
            word=word+"X"
            pairs=[word[i:i+3] for i in range(0,len(word),3)]
            plaintextList.extend(pairs)
    # print(f"""Obtained plaintext Triagraphs are 
    # {plaintextList}""")
    # print("Enter Key Matrix ")
    a=13
    b=22
    c=3
    d=4
    e=15
    f=6
    g=17
    h=8
    i=19
    if (a and b and c and d and e and f and g and h and i)>=0 and(a and b and c and d and e and f and g and h and i)<26:
        key=np.array([a,b,c,d,e,f,g,h,i]).reshape(3,3)
        # print("Matrix A(key)=")
        # print(key)
        # print()
    # print("Trigraphs letters")
    fullCipherList=[]
    for i,trigraph in enumerate(plaintextList):
        IndList=[]
        for j,IndAlpha in enumerate(trigraph):
            for index,alpha in enumerate(alphabet.upper( )):
                if alpha==IndAlpha:
                    IndList.append(index)
                else:
                    continue
        # print(f"{list(trigraph)}={IndList}")
        IndList=np.array(IndList).reshape(3,1)
        output=(np.matmul(key,IndList))%26
        # Obtaining cipher text
        # print(f"output {output}")
    
        cipherlist=[]
        for num in output:
            for m,cipher in enumerate(alphabet.upper()):
                if num==m:
                    cipherlist.append(cipher)
                else:
                    continue
        # print(f"{np.array(output).reshape(1,3)}={cipherlist}")
        fullCipherList.extend(cipherlist)

    # Extracting Cipher text
    CipherText=''
    for text in fullCipherList:
        CipherText=CipherText+text

    # print("Cipher Text is ")
    # print(CipherText)
    return CipherText
        