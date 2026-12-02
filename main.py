# password = input("Enter password: ")
# upper = 0
# integer = 0
# lower = 0
# special = 0
# for ch in password:
#     if(ch==ch.upper()):
#         upper=1
#     if(ch==ch.lower()):
#         lower=1
#     if(ch.isdigit()):
#         integer=1
#     if(('!'<=ch<='%')or(ch==',')or(ch=='<')or(ch=='>')or(ch=='?')):
#         special=1
# if(upper and lower and special and integer):
#     print("Strong Password !")

import getpass
import string
import math
def password_strength(passwd:str)->tuple[int,list[str],str]:
    feedback=[]
    pool = 0
    if any(ch.isupper() for ch in passwd):
        pool += 26
    if any(ch.islower() for ch in passwd):
        pool += 26
    if any(ch.isdigit() for ch in passwd):
        pool += 10
    if any(ch in string.punctuation for ch in passwd):
        pool += len(string.punctuation)
    entropy = len(passwd)*math.log2(pool)
    score = min(100,int(entropy/75*100))

    if len(passwd) < 12:
         feedback.append("Use at least 12 characters (longer is better).")
    if passwd.lower() == passwd or passwd.upper() == passwd:
        feedback.append("Mix uppercase and lowercase letters.")
    if not any(c.isdigit() for c in passwd):
        feedback.append("Add some numbers.")
    if not any(c in string.punctuation for c in passwd):
        feedback.append("Add some symbols.")
    msg = ''
    if score < 30:
        msg = "Very weak !"
    elif score < 50:
        msg = "Weak !"
    elif score < 70:
        msg = "Good !"
    elif score < 90:
        msg = "Very Strong !"
            
    return max(0, min(100, score)), feedback, msg
def main()-> None:
    passwd = getpass.getpass("Enter password: ")
    if not passwd:
        print("No Password entered !")
        return
    score, feedback, msg = password_strength(passwd)
    print(f"\nStrength: {score}/100")
    print(f"\n({msg})")
    print(f"\n{feedback}")
if __name__ == '__main__':
    main()