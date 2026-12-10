from flask import Flask,render_template,jsonify,request,url_for,session
import sqlite3
import numpy as np 
def cryptographic_encryption(password):
    alphabet='abcdefghijklmnopqrstuvwxyz'
    statement=password
    plaintext=statement.upper().strip()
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
    fullCipherList=[]
    for i,trigraph in enumerate(plaintextList):
        IndList=[]
        for j,IndAlpha in enumerate(trigraph):
            for index,alpha in enumerate(alphabet.upper( )):
                if alpha==IndAlpha:
                    IndList.append(index)
                else:
                    continue
        IndList=np.array(IndList).reshape(3,1)
        output=(np.matmul(key,IndList))%26    
        cipherlist=[]
        for num in output:
            for m,cipher in enumerate(alphabet.upper()):
                if num==m:
                    cipherlist.append(cipher)
                else:
                    continue
        fullCipherList.extend(cipherlist)

    CipherText=''
    for text in fullCipherList:
        CipherText=CipherText+text
    return CipherText
        
def connect_db():
    connection=sqlite3.connect('database/database.db')
    connection.row_factory=sqlite3.Row
    return connection

connection=connect_db()
cursor=connection.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS USER_INFO(
    NAME TEXT NOT NULL UNIQUE,
    GENDER TEXT NOT NULL,
    PASSWORD TEXT  NOT NULL UNIQUE
    )
    """)
cursor.execute("""
    CREATE TABLE IF NOT EXISTS EXPENDITURE_INFO(
    DATE TEXT NOT NULL,
    EXPENDITURE INT NOT NULL CHECK(EXPENDITURE>0),
    CATEGORY TEXT NOT NULL,
    PLANNED TEXT NOT NULL,
    USERNAME TEXT NOT NULL)
    """)
cursor.execute("""
    CREATE TABLE IF NOT EXISTS EXPENDITURE_SUMMARY(
    DATE TEXT NOT NULL,
    TOTAL INT NOT NULL
    )
    """)

app=Flask(__name__)
app.secret_key="Shebeli"
@app.route('/')
def login():
    return render_template('login.html')

@app.route('/login_acc',methods=["POST"])
def login_operations():
    data=request.get_json()
    user_name=str(data.get('user_name')).strip()
    password=str(data.get('password')).strip()
    user_lore=str(data.get('user'))
    connection=connect_db()
    cursor=connection.cursor()
    cursor.execute("SELECT * FROM USER_INFO")
    registered_users=cursor.fetchall()
    if user_lore=="REGULAR USER":
        if len(user_name)>0 and len(password)>0:
            password=cryptographic_encryption(password=password)
            counter=0
            for row in registered_users:
                if (user_name==row[0] and password==row[-1]):
                    counter+=1
                    break
            if counter==1:
                session["username"]=user_name
                return jsonify({
                    "success":True,
                    "redirect_url":url_for('home')
                })
            else:
                message="Incorrect particulars"
                return jsonify({
                    "success":False,
                    "message":message
                })
        else:
            message="Please FILL all fields"
            return jsonify({
                "success":False,
                "message":message
            }) 
    elif user_lore=="ADMIN":
            if len(user_name)>0 and len(password)>0:
                if user_name=="SHEBELI" and password=="shebby@100":
                    return jsonify({
                        "success":True,
                        "redirect_url":url_for('admin_page')
                    })
                else:
                    message="Incorrect particulars"
                    return jsonify({
                        "success":False,
                        "message":message
                    })
            else:
                message="Please FILL all fields"
                return jsonify({
                    "success":False,
                    "message":message
                }) 

@app.route('/home')
def home():
    return render_template('home.html')
@app.route('/record_expenditure',methods=['POST'])
def record_operations():
    username=session.get('username')
    data=request.get_json()
    date=str(data.get('date'))
    category=str(data.get("category"))
    amount=str(data.get('amount'))
    plan=str(data.get('plan'))
    if (len(date.strip())>0 and len(category.strip())>0 and len(amount.strip())>0):
        amount=float(amount)
        if amount>0:
            data_tuple=(date,amount,category,plan,username)
            connection=connect_db()
            cursor=connection.cursor()
            cursor.execute("""
            INSERT INTO EXPENDITURE_INFO(
                DATE,
                EXPENDITURE,
                CATEGORY,
                PLANNED,
                USERNAME)
                VALUES(?,?,?,?,?)
            """,data_tuple)
            connection.commit()
            message="Expenditure submitted successfully"
        else:
            message="Amount is invalid"
    else:
        message="Please FILL all fields"
    return jsonify({
        "message":message
    })

@app.route('/create')
def create():
    return render_template('create.html')

@app.route('/create_acc',methods=["POST"])
def create_operations() :
    data=request.get_json()
    user_name=data.get('user_name')
    password=data.get('password')
    gender=data.get('gender')
    if len((str(user_name)).strip())>0 and len((str(password)).strip())>3:
        connection=connect_db()
        cursor=connection.cursor()
        password=cryptographic_encryption(password=password)
        cursor.execute("""
            INSERT INTO USER_INFO(
            NAME,
            GENDER,
            PASSWORD
            )
            VALUES(?,?,?)
            """,(user_name,gender,password))
        connection.commit()
        message="Successfully created account"
    elif len((str(user_name)).strip())==0 or len((str(password)).strip())==0:
        message="Please Fill username and password fields"
    else:
        message="Particulars are not eligible"
    return jsonify({
            "message":message
        })

@app.route('/retrieve')
def retrieve():
    return render_template('retrieve.html')

@app.route('/retrieve_operations',methods=['POST'])
def retrieve_operation():
    data=request.get_json()
    date=data.get('date')
    username=session.get('username')
    if len(str(date))>0:
        connection=connect_db()
        cursor=connection.cursor()
        cursor.execute("SELECT * FROM EXPENDITURE_INFO")
        records=cursor.fetchall()
        for row in records:
            if (date==row["DATE"] and username==row["USERNAME"]):
                cursor.execute("""
                    SELECT * FROM EXPENDITURE_INFO
                    WHERE DATE=? AND USERNAME=?
                    """,(date,username))
                record=cursor.fetchone()
                return jsonify({
                    "message":"",
                    "date":date,
                    "amount":record[1],
                    "category":record[2],
                    "plan":record[3]
                })
        else:
            return jsonify({
                "message":f"No expenditure recorded on {date} ",
                "date":"_________",
                "amount":"________",
                "category":"________",
                "plan":"________" 
            })
    else:
        message="Please select date"
        return jsonify({
            "message":message,
            "date":"_________",
            "amount":"________",
            "category":"________",
            "plan":"________"
        })

@app.route('/admin_page')
def admin_page():
    return render_template('admin_home.html')
@app.route('/admin',methods=["GET"])
def admin():
    connection=connect_db()
    cursor=connection.cursor()
    cursor.execute("""
    SELECT COUNT(*)
    FROM USER_INFO
    """)
    Number=cursor.fetchone()[0]
    cursor.execute("""
        SELECT COUNT(*)
        FROM USER_INFO
        WHERE GENDER=?
        """,("MALE",))
    Nmale=cursor.fetchone()[0]
    cursor.execute("""
        SELECT COUNT(*)
        FROM USER_INFO
        WHERE GENDER=?
        """,("FEMALE",))
    Nfemale=cursor.fetchone()[0]
    return jsonify({
        "Number":Number,
        "Nmale":Nmale,
        "Nfemale":Nfemale
    })
@app.route('/log_out')
def log_out():
    session.clear()
    return render_template('login.html')
if __name__=="__main__":
    app.run(debug=False)