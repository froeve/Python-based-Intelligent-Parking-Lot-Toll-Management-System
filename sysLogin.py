<<<<<<< HEAD
import tkinter
import pymysql

def logincheck(root,inputuser,inputpwd):
    userval = inputuser.get()
    pwdval = inputpwd.get()
    db = pymysql.connect(host='127.0.0.1', port=3306, user='root',
                    passwd='12345678', db='AICarNumber')
    cursor = db.cursor()
    sqlstr ="select * from user where username='"+userval+"' and pwd='"+pwdval+"'"
    cursor.execute(sqlstr)
    results = cursor.fetchall()
    if (len(results) >0):
    #if (userval == "admin"):
        print("验证通过！")
        root.quit()
        root.destroy()
    else:
        print("验证失败！")
    db.close()


def login():
    print("login...")
    root = tkinter.Tk()
    root.title("登录界面")
    root.geometry("250x70+400+200")
    username = tkinter.StringVar()
    passwd = tkinter.StringVar()
    tkinter.Label(root,text="用户名：").grid(row=0)
    tkinter.Label(root,text="密码：").grid(row=1)
    tkinter.Entry(root, textvariable=username).grid(row=0,column=1)
    tkinter.Entry(root, textvariable=passwd).grid(row=1, column=1)
    #tkinter.Button(root, text="登录", command=logincheck).grid(row=0,column=2,rowspan=2)
    tkinter.Button(root, text="登录", command=(lambda tk=root,x=username,y=passwd:logincheck(tk,x,y)))\
        .grid(row=0,column=2,rowspan=2)

    root.mainloop()

if __name__ == "__main__":
=======
import tkinter
import pymysql

def logincheck(root,inputuser,inputpwd):
    userval = inputuser.get()
    pwdval = inputpwd.get()
    db = pymysql.connect(host='127.0.0.1', port=3306, user='root',
                    passwd='12345678', db='AICarNumber')
    cursor = db.cursor()
    sqlstr ="select * from user where username='"+userval+"' and pwd='"+pwdval+"'"
    cursor.execute(sqlstr)
    results = cursor.fetchall()
    if (len(results) >0):
    #if (userval == "admin"):
        print("验证通过！")
        root.quit()
        root.destroy()
    else:
        print("验证失败！")
    db.close()


def login():
    print("login...")
    root = tkinter.Tk()
    root.title("登录界面")
    root.geometry("250x70+400+200")
    username = tkinter.StringVar()
    passwd = tkinter.StringVar()
    tkinter.Label(root,text="用户名：").grid(row=0)
    tkinter.Label(root,text="密码：").grid(row=1)
    tkinter.Entry(root, textvariable=username).grid(row=0,column=1)
    tkinter.Entry(root, textvariable=passwd).grid(row=1, column=1)
    #tkinter.Button(root, text="登录", command=logincheck).grid(row=0,column=2,rowspan=2)
    tkinter.Button(root, text="登录", command=(lambda tk=root,x=username,y=passwd:logincheck(tk,x,y)))\
        .grid(row=0,column=2,rowspan=2)

    root.mainloop()

if __name__ == "__main__":
>>>>>>> 145f8fb3d29137a7bbea8d816664c26791275194
    login()