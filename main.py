import socket as sokt;
import secrets;
import string;
import argparse as ag;
from urllib.parse import urlparse as urlc;
import sqlite3 as sq;

#Creating table in database
connect=sq.connect("database.db")       
cursor=connect.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS urls(
        Short_code TEXT ,
        Original_url TEXT NOT NULL,
        Resolve_count INTEGER
    )
    """)
connect.commit()

# all functions

def checkValidity(param):
    parsedurl=urlc(param)
    if  (parsedurl.scheme not in ("https","http")) or not(bool(parsedurl.netloc)):
        print("Error : invalid URL, wrong Network Protocols")
        return False

    
    try:
        sokt.gethostbyname(parsedurl.netloc)
        # print("valid URL")
        return True
        
    except sokt.gaierror:
        print("Error : invalid URL domain not exist")
        return False
def makecode():
    a=string.ascii_lowercase + string.digits
    code=""
    
    for i in range(6):
        code=code+secrets.choice(a)
    return code
def addToDatabase(param1,param2):
    cursor.execute("INSERT INTO urls (Short_code, Original_url,Resolve_count) values (?,?,0)",(param1,param2))
    connect.commit()
def showCode(code):
    print("Short code:",code)
def isAlreadyExist(param,param2=None):
        if not param2==None:

            
            cursor.execute("SELECT * FROM urls WHERE Original_url=?",(param,))
            if not cursor.fetchone()==None:            
                cursor.execute("UPDATE urls SET Short_code = ?  WHERE Original_url = ?",(param2,param,))
                connect.commit()
                print("Short Code : ",param2)
                return True
            else: 
                return False            
        else:
            cursor.execute("SELECT * FROM urls WHERE Original_url=?",(param,))            
            b=cursor.fetchone()
            if b==None:
                return False
            print("URL already assigned a code")
            print("Short Code :",b[0])
            return True
        
def searchurl(para):
    cursor.execute("SELECT * FROM urls WHERE Short_code = ?",(para,))
    result=cursor.fetchall()
    if result is None:
        print("Error : wrong code entered")
        return
    for i in result:
        print("\nURL :",i[1],"\n")
             
def isAliasExist(param1):
        cursor.execute("SELECT * FROM urls WHERE Short_code=?",(param1,))        
        if not cursor.fetchone()==() or not cursor.fetchall()==[] or not cursor.fetchone()==None:
            print("Error : Short code already taken, Assigning a new code") 
            return True 
        else:
            print("niche")
            return False 
def increamentcount(param1):
        cursor.execute("SELECT * FROM urls WHERE Short_code = ?",(param1,))
        cell=cursor.fetchone()
        newcount=cell[2]+1
        cursor.execute("UPDATE  urls SET Resolve_count = ?  WHERE Short_code = ?",(newcount,param1,))
        connect.commit()
        print(f"Short code was resolved {newcount} times")

    
    

  

parser=ag.ArgumentParser(
    prog="URL-Shortener",
    description="This is a simple url shortener made by Eklavya (1st year B-tech.)"
)
subparser=parser.add_subparsers(dest="command")


#for command <shorten>
shorten_subparse=subparser.add_parser("shorten")   
shorten_subparse.add_argument("url") 
shorten_subparse.add_argument("--alias") 



#for command <resolve>
resolve_subparse=subparser.add_parser("resolve")
resolve_subparse.add_argument("code")


#for listing all links and code
subparser.add_parser("list")
args=parser.parse_args()

# logic
if args.command=="shorten":    
    if(checkValidity(args.url) and not isAlreadyExist(args.url,args.alias)):
        code=makecode() 
        if not args.alias==None and not isAliasExist(args.alias):
            code=args.alias  
        if not isAlreadyExist(args.url,args.alias):               #calling the function for check the link
            addToDatabase(code,args.url)                          #adding to database
        showCode(code)

elif args.command=="resolve":
    increamentcount(args.code)
    searchurl(args.code)                                          #finding URL in database
    
elif args.command=="list":
    cursor.execute("SELECT * FROM urls")                          #listing all URLs
    for i in cursor.fetchall():
        print("\nShort Code :",i[0],"\nURL :",i[1],"\nResolve Count :",i[2],"\n")

else:
     print("Error : invalid command")
     
