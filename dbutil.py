<<<<<<< HEAD
import pymysql
import pandas as pd
import uuid
#https://blog.csdn.net/Saki_Python/article/details/134135687
#停车场车辆表
def getParkVehicle():
    db = pymysql.connect(host='127.0.0.1', port=3306, user='root',
                         passwd='123456', db='AICarNumber')
    cursor = db.cursor()
    sqlstr = "select * from ParkVehicle "
    cursor.execute(sqlstr)
    results = cursor.fetchall()
    frame = pd.DataFrame(list(results),columns=["id","carnumber","inorouttime","price","state"])
    return frame

#停车场车辆表
def getLast10ParkVehicle():
    db = pymysql.connect(host='127.0.0.1', port=3306, user='root',
                         passwd='123456', db='AICarNumber')
    cursor = db.cursor()
    sqlstr = "select * from ParkVehicle order by inorouttime desc limit 10 "
    cursor.execute(sqlstr)
    results = cursor.fetchall()
    frame = pd.DataFrame(list(results),columns=["id","carnumber","inorouttime","price","state"])
    return frame

#停车场信息表
def getParkInfo():
    db = pymysql.connect(host='127.0.0.1', port=3306, user='root',
                         passwd='123456', db='AICarNumber')
    cursor = db.cursor()
    sqlstr = "select * from ParkInfo "
    cursor.execute(sqlstr)
    results = cursor.fetchall()
    frame = pd.DataFrame(list(results),columns=["id","carnumber","inorouttime","price","state"])
    return frame


def insertParkVehicle(carnumber,inorouttime,state,price=None):
    print("insertParkVehicle: start...")
    id = str(uuid.uuid1())
    db = pymysql.connect(host='127.0.0.1', port=3306, user='root',
                         passwd='123456', db='AICarNumber')
    cursor = db.cursor()
    if price == None:
        sqlstr = "insert into ParkVehicle(id,carnumber,inorouttime,state) values('" \
                 + str(id) + "','" + str(carnumber) + "','" + str(inorouttime) + "','" + str(state) + "')"
    else:
        sqlstr = "insert into ParkVehicle(id,carnumber,inorouttime,state,price) values('"\
                 +str(id)+"','"+str(carnumber)+"','"+str(inorouttime)+"','"+str(state)+"','"+str(price)+"')"
    try:
        print("insertParkVehicle: ", sqlstr)
        cursor.execute(sqlstr)
    except Exception as e:
        print(e)
    db.commit()
    return


def DeleteParkVehicle(carnumber):
    print("DeleteParkVehicle: start...")
    id = str(uuid.uuid1())
    db = pymysql.connect(host='127.0.0.1', port=3306, user='root',
                         passwd='123456', db='AICarNumber')
    cursor = db.cursor()
    sqlstr = "delete from ParkVehicle where carnumber = '" +carnumber + "'; "
    try:
        print("DeleteParkVehicle: ", sqlstr)
        cursor.execute(sqlstr)
    except Exception as e:
        print(e)
    db.commit()
    return


def insertParkInfo(carnumber,inorouttime,state,price=None):
    print("insertParkInfo: start...")
    id = str(uuid.uuid1())
    db = pymysql.connect(host='127.0.0.1', port=3306, user='root',
                         passwd='123456', db='AICarNumber')
    cursor = db.cursor()
    if price == None:
        sqlstr = "insert into ParkInfo(id,carnumber,inorouttime,state) values('" \
                 + id + "','" + str(carnumber) + "','" + inorouttime + "','" + str(state) + "')"
    else:
        sqlstr = "insert into ParkInfo(id,carnumber,inorouttime,state,price) values('"\
                 +id+"','"+str(carnumber)+"','"+inorouttime+"','"+str(state)+"','"+str(price)+"')"
    try:
        print("insertParkInfo:", sqlstr)
        cursor.execute(sqlstr)
    except Exception as e:
        print(e)

    db.commit()
=======
import pymysql
import pandas as pd
import uuid
#https://blog.csdn.net/Saki_Python/article/details/134135687
#停车场车辆表
def getParkVehicle():
    db = pymysql.connect(host='127.0.0.1', port=3306, user='root',
                         passwd='123456', db='AICarNumber')
    cursor = db.cursor()
    sqlstr = "select * from ParkVehicle "
    cursor.execute(sqlstr)
    results = cursor.fetchall()
    frame = pd.DataFrame(list(results),columns=["id","carnumber","inorouttime","price","state"])
    return frame

#停车场车辆表
def getLast10ParkVehicle():
    db = pymysql.connect(host='127.0.0.1', port=3306, user='root',
                         passwd='123456', db='AICarNumber')
    cursor = db.cursor()
    sqlstr = "select * from ParkVehicle order by inorouttime desc limit 10 "
    cursor.execute(sqlstr)
    results = cursor.fetchall()
    frame = pd.DataFrame(list(results),columns=["id","carnumber","inorouttime","price","state"])
    return frame

#停车场信息表
def getParkInfo():
    db = pymysql.connect(host='127.0.0.1', port=3306, user='root',
                         passwd='123456', db='AICarNumber')
    cursor = db.cursor()
    sqlstr = "select * from ParkInfo "
    cursor.execute(sqlstr)
    results = cursor.fetchall()
    frame = pd.DataFrame(list(results),columns=["id","carnumber","inorouttime","price","state"])
    return frame


def insertParkVehicle(carnumber,inorouttime,state,price=None):
    print("insertParkVehicle: start...")
    id = str(uuid.uuid1())
    db = pymysql.connect(host='127.0.0.1', port=3306, user='root',
                         passwd='123456', db='AICarNumber')
    cursor = db.cursor()
    if price == None:
        sqlstr = "insert into ParkVehicle(id,carnumber,inorouttime,state) values('" \
                 + str(id) + "','" + str(carnumber) + "','" + str(inorouttime) + "','" + str(state) + "')"
    else:
        sqlstr = "insert into ParkVehicle(id,carnumber,inorouttime,state,price) values('"\
                 +str(id)+"','"+str(carnumber)+"','"+str(inorouttime)+"','"+str(state)+"','"+str(price)+"')"
    try:
        print("insertParkVehicle: ", sqlstr)
        cursor.execute(sqlstr)
    except Exception as e:
        print(e)
    db.commit()
    return


def DeleteParkVehicle(carnumber):
    print("DeleteParkVehicle: start...")
    id = str(uuid.uuid1())
    db = pymysql.connect(host='127.0.0.1', port=3306, user='root',
                         passwd='123456', db='AICarNumber')
    cursor = db.cursor()
    sqlstr = "delete from ParkVehicle where carnumber = '" +carnumber + "'; "
    try:
        print("DeleteParkVehicle: ", sqlstr)
        cursor.execute(sqlstr)
    except Exception as e:
        print(e)
    db.commit()
    return


def insertParkInfo(carnumber,inorouttime,state,price=None):
    print("insertParkInfo: start...")
    id = str(uuid.uuid1())
    db = pymysql.connect(host='127.0.0.1', port=3306, user='root',
                         passwd='123456', db='AICarNumber')
    cursor = db.cursor()
    if price == None:
        sqlstr = "insert into ParkInfo(id,carnumber,inorouttime,state) values('" \
                 + id + "','" + str(carnumber) + "','" + inorouttime + "','" + str(state) + "')"
    else:
        sqlstr = "insert into ParkInfo(id,carnumber,inorouttime,state,price) values('"\
                 +id+"','"+str(carnumber)+"','"+inorouttime+"','"+str(state)+"','"+str(price)+"')"
    try:
        print("insertParkInfo:", sqlstr)
        cursor.execute(sqlstr)
    except Exception as e:
        print(e)

    db.commit()
>>>>>>> 145f8fb3d29137a7bbea8d816664c26791275194
    return