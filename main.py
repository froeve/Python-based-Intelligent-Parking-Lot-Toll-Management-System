<<<<<<< HEAD
# C:\Programs\Python\Python37\python.exe -m pip install pygame
# pandas解析excel
# C:\Programs\Python\Python37\python.exe -m pip install xlrd
# Install openpyxl instead

#pip install pygame
import cv2
import pygame
import logging
import mylogger
import btn
import ocrutil
import dbutil
import time
import timeutil
import matplotlib.pyplot as plt
import datetime

import sysLogin
# sysLogin.login()

# 背景设置、线条与框的布局、tip信息
def backgroundLayout(screen):
    # 绘制矩形底色，第三个区域参数：left,top,width,height，其中left,top为左上角坐标，width,height为矩形的款核稿
    pygame.draw.rect(screen, BG, (650, 2, 350, 640)) #heigh最大484？
    # 绘制横线，第三、四个参数表示线段的两个端点位置，线条粗细值为1
    pygame.draw.aaline(screen, GREEN, (662, 50), (980, 50), 1)
    # 绘制信息矩形框
    pygame.draw.rect(screen, GREEN, (650, 350, 342,85),1)

    # 剩余车位
    k =Total - carn
    if k<10:
        # 剩余车位
        sk='0'+str(k)
    else:
        sk =str(k)
    # 使用系统字体
    xtfont = pygame.font.SysFont('SimHei', 20)
    # 重新开始按钮
    textstart = xtfont.render('共有车位：'+str(Total)+'  剩余车位：'+sk, True,WHITE)
    # 获取文字图像位置
    text_rect = textstart.get_rect()
    # 设置文字图像中心点
    text_rect.centerx =820
    text_rect.centery =30
    # 绘制内容
    screen.blit(textstart, text_rect)


# 停车场信息表头
def parklistHead(screen):
    # 使用系统字体
    xtfont = pygame.font.SysFont('SimHei', 15)
    # 重新开始按钮
    textstart = xtfont.render('  车号       时间    ', True,WHITE)
    # 获取文字图像位置
    text_rect = textstart.get_rect()
    # 设置文字图像中心点
    text_rect.x = 700 # text_rect.centerx =820
    text_rect.y = 60 # text_rect.centery =70
    # 绘制内容
    screen.blit(textstart, text_rect)
    pass


# 停车场车辆信息列表
def parkCarInfo(screen):
    # 使用系统字体
    xtfont = pygame.font.SysFont('SimHei', 12)
    # 获取文档表信息
    #cars = pi_table[['carnumber', 'date', 'state']].values
    cars = pi_table[['carnumber', 'inorouttime', 'state']].values   #pi_table：从数据库中获取到的停车信息
    # 页面就绘制10辆车信息
    if len(cars) > 10:
        #cars = pd.read_excel(path + '停车场车辆表.xlsx', skiprows=len(cars) - 10, sheet_name='data').values
        cars = dbutil.getLast10ParkVehicle()
    # 动态绘制y点变量
    n=0
    # 循环文档信息
    for car in cars:
        n+=1
        # 车辆车号 车辆进入时间
        textstart = xtfont.render( str(car[0])+'       '+str(car[1]), True, WHITE)
        # 获取文字图像位置
        text_rect = textstart.get_rect()
        # 设置文字图像中心点
        text_rect.x = 710 # text_rect.centerx = 820
        text_rect.centery = 70+20*n
        # 绘制内容
        screen.blit(textstart, text_rect)
    pass


# # 绘制满预警提示内容到屏幕
# def warninginfo(screen, week_info):
#     # def text6(screen, week_info):
#     pygame.draw.rect(screen, YELLOW, ((2, 2), (640, 40)))
#     xtfont = pygame.font.SysFont('SimHei', 22)
#     textweek_day = xtfont.render(week_info, True, RED)
#     # 获取文字图像位置
#     text_rectw = textweek_day.get_rect()
#     # 设置文字图像中心点
#     text_rectw.centerx = 322
#     text_rectw.centery = 20
#     # 绘制内容
#     screen.blit(textweek_day, text_rectw)


# 历史信息 满预警信息，显示在视频上方
def screenTipInfo(screen, txt1, txt2, txt3):
    # 使用系统字体
    xtfont = pygame.font.SysFont('SimHei', 15)
    texttxt1 = xtfont.render(txt1, True, GREEN)
    # 获取文字图像位置
    text_rect = texttxt1.get_rect()
    # 设置文字图像中心点
    text_rect.centerx = 820
    text_rect.centery = 355 + 20
    # 绘制内容
    screen.blit(texttxt1, text_rect)

    texttxt2 = xtfont.render(txt2, True, GREEN)
    # 获取文字图像位置
    text_rect = texttxt2.get_rect()
    # 设置文字图像中心点
    text_rect.centerx = 820
    text_rect.centery = 355 + 40
    # 绘制内容
    screen.blit(texttxt2, text_rect)

    texttxt3 = xtfont.render(txt3, True, GREEN)
    # 获取文字图像位置
    text_rect = texttxt3.get_rect()
    # 设置文字图像中心点
    text_rect.centerx = 820
    text_rect.centery = 355 + 60
    # 绘制内容
    screen.blit(texttxt3, text_rect)

    # # 满预警
    # kcar = pi_info_table[pi_info_table['state'] == 2]
    # # kcars = kcar['date'].values
    # kcars = kcar['inorouttime'].values
    # # 周标记 0代表周一,  默认周一车位比较紧张。如果之前有出现过车位已满的情况，就取这一天的是星期几 作为比较忙的星期数。
    # week_number = 0
    # for k in kcars:
    #     week_number = timeutil.get_week_numbeer(k)
    #
    # # localtime = time.strftime('%Y-%m-%d %H:%M', time.localtime())
    # localtime = time.strftime('%Y-%m-%d %H:%M:%S', time.localtime())
    #
    # # 根据时间返回周标记 0代表周一
    # week_localtime = timeutil.get_week_numbeer(localtime)
    # if week_number == 0:
    #     if week_localtime == 6:
    #         warninginfo(screen, '根据数据分析，明天可能出现车位紧张的情况，请提前做好调度！')  # text6
    #     elif week_localtime == 0:
    #         warninginfo(screen, '根据数据分析，今天可能出现车位紧张的情况，请做好调度！')  # text6
    # else:
    #     if week_localtime + 1 == week_number:
    #         warninginfo(screen, '根据数据分析，明天可能出现车位紧张的情况，请提前做好调度！')  # text6
    #     elif week_localtime == week_number:
    #         warninginfo(screen, '根据数据分析，今天可能出现车位紧张的情况，请做好调度！')  # text6
    # pass

# 背景文图案：车辆出库信息、在库时间最长信息
# def text0(screen):
def outParkinfo(screen):
    xtfont = pygame.font.SysFont('SimHei', 15)
    # 重新开始按钮
    textstart = xtfont.render('出库车辆信息', True, GREEN)
    # 获取文字图像位置
    text_rect = textstart.get_rect()
    # 设置文字图像中心点 x，y坐标（文字多少，会导致文本中心点有区别）,
    text_rect.centerx = 695 #675
    text_rect.centery = 365
    # 绘制内容
    screen.blit(textstart, text_rect)
    cars = pi_table[['carnumber', 'inorouttime', 'state']].values
    if len(cars) > 0:
        longcar = cars[0][0]
        cartime = cars[0][1]
        # 使用系统字体
        xtfont = pygame.font.SysFont('SimHei', 15)
        # 转换当前时间 2018-12-11 16:18
        #localtime = time.strftime('%Y-%m-%d %H:%M', time.localtime())
        localtime = time.strftime('%Y-%m-%d %H:%M:%S', time.localtime())
        htime = timeutil.DtCalc(str(cartime), localtime)
        # 重新开始按钮
        textscar = xtfont.render("停车时间最长车辆：" + str(longcar), True, WHITE)
        texttime = xtfont.render("       停车时间：" + str(htime) + '小时', True, WHITE)
        # 获取文字图像位置
        text_rect1 = textscar.get_rect()
        text_rect2 = texttime.get_rect()
        # 设置文字图像中心点
        text_rect1.x = 650 # text_rect1.centerx = 820
        text_rect1.y = 300 # text_rect1.centery = 320
        text_rect2.x = 650 # text_rect2.centerx = 820
        text_rect2.y = 320 # text_rect2.centery = 335
        # 绘制内容
        screen.blit(textscar, text_rect1)
        screen.blit(texttime, text_rect2)
    pass


# #绘制收入统计图表区域
# def incomeInfo(screen):
#     # 计算price列 和
#     sum_price = pi_info_table['price'].sum()
#     # print(str(sum_price) + '元')
#     # 使用系统字体
#     xtfont = pygame.font.SysFont('SimHei', 20)
#     # 重新开始按钮
#     textstart = xtfont.render('共计收入：' + str(int(sum_price)) + '元', True, WHITE)
#     # 获取文字图像位置
#     text_rect = textstart.get_rect()
#     # 设置文字图像中心点
#     text_rect.centerx = 1200
#     text_rect.centery = 30
#     # 绘制内容
#     screen.blit(textstart, text_rect)
#     # 加载图像
#     image = pygame.image.load('file/income.png')
#     # 设置图片大小
#     image = pygame.transform.scale(image, (390, 430))
#     # 绘制月收入图表
#     screen.blit(image, (1000,50))

WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
BLUE = (0, 120, 215)
RED = (220, 20, 60)
YELLOW = (255, 255, 0)
# 一共有多少车位
Total =5

# 信息内容
txt1 = ''
txt2 = ''
txt3 = ''

#初始化日志配置
mylogger.config_log('file/ret.log')
# 后面可以使用info、debug等方法将打印输出到文件，替换print打印输出
logging.info('程序开始执行')

# 读取文件内容
# pi_info_table = pd.read_excel(path+'停车场信息表.xlsx', sheet_name='data')
pi_info_table = dbutil.getParkInfo()

#pi_table = pd.read_excel(path+'停车场车辆表.xlsx', sheet_name='data')
pi_table = dbutil.getParkVehicle()  #从数据库中获取停车信息
cars = pi_table[['carnumber', 'inorouttime', 'state']].values
# 已进入车辆数量
carn =len(cars)
print(cars)

# pygame初始化
pygame.init()

# 设置窗体名称
pygame.display.set_caption('智能停车场车牌识别计费系统')
# 图标
ic_launcher = pygame.image.load('file/icon.jpg')
# 设置图标
pygame.display.set_icon(ic_launcher)
# 设置窗体大小
size = 1000, 484
screen=pygame.display.set_mode(size)
# 设置背景颜色
DARKBLUE = (73, 119, 142)
BG = DARKBLUE  # 指定背景颜色
screen.fill(BG)

#检查摄像头
try:
    cam = cv2.VideoCapture(0)
except:
    # print('请连接摄像头')
    logging.ERROR('请连接摄像头')

# 月收入统计分析界面开关
income_switch = False

# 设置帧率（屏幕每秒刷新的次数）
FPS = 60
# 游戏循环帧率设置
clock = pygame.time.Clock()

Running =True
while Running:
    # 从摄像头读取图片
    sucess, img = cam.read()
    # cv2.imshow("frame", img)
    # if cv2.waitKey(1) & 0xFF == ord('q'):
    #     break
    # 保存图片到本地目录
    cv2.imwrite('file/temp.jpg', img)
    # 加载图像到显示窗口
    image = pygame.image.load('file/temp.jpg')
    # 设置图片大小,返回一个surface对象（image）
    image = pygame.transform.scale(image, (640, 480))
    # 绘制视频画面，blit函数：将image绘制在screen上，第二个参数表示图片左上角的xy坐标
    screen.blit(image, (2, 2))

    # 背景设置、线条与框的布局、tip信息
    backgroundLayout(screen)
    # 停车场信息表头
    parklistHead(screen)
    # 停车场车辆信息
    parkCarInfo(screen)
    # #绘制提示信息
    screenTipInfo(screen,txt1,txt2,txt3)
    # 出库车辆信息、最长停车信息
    outParkinfo(screen)  #text0(screen)

    # 创建识别按钮
    button_go = btn.Button(screen, (640, 480), 150, 60, BLUE, WHITE, "识别", 25)
    # 绘制创建的按钮
    button_go.draw_button()

    # # 创建分析按钮
    # button_go1 = btn.Button(screen, (990, 480), 100, 40, BLUE, WHITE, "收入统计", 18)
    # # 绘制创建的按钮
    # button_go1.draw_button()
    #
    # # 判断是否开启了收入统计按钮
    # if income_switch:
    #     # 开启时候绘制页面
    #     incomeInfo(screen)
    #     pass
    # else:
    #     pass

    for event in pygame.event.get():
        # 关闭页面游戏退出
        if event.type == pygame.QUIT:
            # 退出
            pygame.quit()
            # 关闭摄像头
            cam.release()
            exit()

        # 判断点击
        elif event.type == pygame.MOUSEBUTTONDOWN:
            # 输出鼠标点击位置
            # print(str(event.pos[0]) + ':' + str(event.pos[1]))
            #`event.pos` 是一个元组，包含鼠标点击位置的 x 和 y 坐标
            if 492 <= event.pos[0] and event.pos[0] <= 642 \
                    and 422 <= event.pos[1] and event.pos[1] <= 482:
                logging.info('点击识别,开始识别...')
                # 获取车牌
                carnumber = ocrutil.getcn()
                logging.info("识别车牌信息："+str(carnumber))
                # 转换当前时间 2018-12-11 16:18
                localtime = time.strftime('%Y-%m-%d %H:%M:%S', time.localtime())

                # 获取车牌号列数据
                carsk = pi_table['carnumber'].values

                # 判断当前识别得车是否为停车场车辆
                if carnumber in carsk:  #如果已经停车，认为是出库
                    txt1 = '车牌号： ' + carnumber
                    # 时间差
                    y = 0
                    # 获取行数用
                    kcar = 0
                    # 获取文档内容
                    # cars = pi_table[['carnumber', 'date', 'state']].values
                    cars = pi_table[['carnumber', 'inorouttime', 'state']].values
                    # 循环数据



                    for car in cars:
                        # 判断当前车辆根据当前车辆获取时间
                        if carnumber == car[0]:
                            # 计算时间差 0，1，2...
                            # y = timeutil.DtCalc(car[1], localtime)
                            y = timeutil.DtCalc(str(car[1]), localtime)
                            break
                        # 行数+1
                        kcar = kcar + 1
                    # 判断停车时间 如果时间
                    if y == 0:
                        y = 1
                    txt2 = '停车费：' + str(3 * y) + '元'
                    txt3 = '出停车场时间：' + localtime
                    # 删除停车场车辆表信息


                    pi_table = pi_table.drop(pi_table[pi_table['carnumber']==carnumber].index, axis=0)

                    # 更新停车场信息
                    pi_info_table = pi_info_table._append({'carnumber': carnumber,
                                                          'inorouttime': localtime,
                                                          'price': 3 * y,
                                                          'state': 1}, ignore_index=True)
                    # 删除停车场车辆表信息 --- 同步到数据库
                    dbutil.DeleteParkVehicle(carnumber)

                    # 更新停车场信息 --同步到数据库
                    dbutil.insertParkInfo(carnumber, localtime, 1, 3 * y)

                    # #保存信息更新xlsx文件
                    # DataFrame(pi_table).to_excel(path + '停车场车辆表' + '.xlsx',
                    #                             sheet_name='data', index=False, header=True)
                    # DataFrame(pi_info_table).to_excel(path + '停车场信息表' + '.xlsx',
                    #                                  sheet_name='data', index=False, header=True)

                    # 停车场车辆
                    carn -= 1
                else:                   #如果未停车，认为是入库
                    if carn < Total:  #车位充足 操作停车场信息表和停车场车辆表
                        # 添加信息到 停车场车辆表
                        pi_table = pi_table._append({'carnumber': carnumber,
                                                    'inorouttime': localtime,
                                                    'state': 0}, ignore_index=True)
                        dbutil.insertParkVehicle(carnumber, localtime, 0, None)

                        # state等于0得时候为 停车场有车位进入停车场，加入到停车场信息表
                        pi_info_table = pi_info_table._append({'carnumber': carnumber,
                                                              'inorouttime': localtime,
                                                              'state': 0}, ignore_index=True)
                        dbutil.insertParkInfo(carnumber, localtime, 0, None)

                        # 车辆数量+1
                        carn += 1
                        # 有停车位提示信息
                        txt1 = '车牌号： ' + str(carnumber)
                        txt2 = '有空余车辆，可以进入停车场'
                        txt3 = '进停车场时间：' + str(localtime)

                    else:
                        # 操作停车场信息表： 状态为 没有成功停车，状态用2表示。
                        # state等于2得时候为 停车场没有车位的时候
                        pi_info_table = pi_info_table._append({'carnumber': carnumber,
                                                              'inorouttime': localtime,
                                                              'state': 2}, ignore_index=True)
                        dbutil.insertParkInfo(carnumber, localtime, 2, None)
                        txt1 = '车牌号： ' + carnumber
                        txt2 = '没有空余车位，不可以进入停车场'
                        txt3 = '时间：' + localtime

            # elif 890 <= event.pos[0] and event.pos[0] <= 990 \
            #         and 440 <= event.pos[1] and event.pos[1] <= 480:
            #     print('分析统计按钮')
            #     if income_switch:
            #         income_switch = False
            #         # 设置窗体大小
            #         size = 1000, 484
            #         screen = pygame.display.set_mode(size)
            #         screen.fill(BG)
            #     else:
            #         income_switch = True
            #         # 设置窗体大小
            #         size = 1400, 484
            #         screen = pygame.display.set_mode(size)
            #         screen.fill(BG)
            #
            #         # 筛选数据
            #         datas = dbutil.getParkInfo()
            #         datas = datas.dropna(subset = ['price','state'])#如果price或state没有值，则去除该记录
            #
            #         datas['inorouttime'] = [datetime.datetime.strftime(x, '%Y-%m-%d') for x in datas['inorouttime']]
            #         groupdata = datas.groupby('inorouttime').sum().reset_index()
            #         print(groupdata)
            #         # 设置字体可以显示中文
            #         plt.rcParams['font.sans-serif'] = ['SimHei']
            #         # # 设置生成柱状图图片大小
            #         plt.figure(figsize=(3, 4))
            #         # # 设置柱状图属性 attr为x轴内容 v1为x轴内容相对的数据
            #         plt.plot(groupdata['inorouttime'], groupdata['price'], 0.2, color="green")
            #         # # 设置柱状图标题
            #         plt.title("收入统计")
            #         # # 设置y轴范围
            #         #plt.ylim((0, max(groupdata['price']) + 50))
            #         # # 生成图片
            #         plt.savefig('file/income.png')
            #         #plt.show()

    pygame.display.flip()
    # 控制游戏最大帧率为 60
    clock.tick(FPS)
    time.sleep(1)


=======
# C:\Programs\Python\Python37\python.exe -m pip install pygame
# pandas解析excel
# C:\Programs\Python\Python37\python.exe -m pip install xlrd
# Install openpyxl instead

#pip install pygame
import cv2
import pygame
import logging
import mylogger
import btn
import ocrutil
import dbutil
import time
import timeutil
import matplotlib.pyplot as plt
import datetime

import sysLogin
# sysLogin.login()

# 背景设置、线条与框的布局、tip信息
def backgroundLayout(screen):
    # 绘制矩形底色，第三个区域参数：left,top,width,height，其中left,top为左上角坐标，width,height为矩形的款核稿
    pygame.draw.rect(screen, BG, (650, 2, 350, 640)) #heigh最大484？
    # 绘制横线，第三、四个参数表示线段的两个端点位置，线条粗细值为1
    pygame.draw.aaline(screen, GREEN, (662, 50), (980, 50), 1)
    # 绘制信息矩形框
    pygame.draw.rect(screen, GREEN, (650, 350, 342,85),1)

    # 剩余车位
    k =Total - carn
    if k<10:
        # 剩余车位
        sk='0'+str(k)
    else:
        sk =str(k)
    # 使用系统字体
    xtfont = pygame.font.SysFont('SimHei', 20)
    # 重新开始按钮
    textstart = xtfont.render('共有车位：'+str(Total)+'  剩余车位：'+sk, True,WHITE)
    # 获取文字图像位置
    text_rect = textstart.get_rect()
    # 设置文字图像中心点
    text_rect.centerx =820
    text_rect.centery =30
    # 绘制内容
    screen.blit(textstart, text_rect)


# 停车场信息表头
def parklistHead(screen):
    # 使用系统字体
    xtfont = pygame.font.SysFont('SimHei', 15)
    # 重新开始按钮
    textstart = xtfont.render('  车号       时间    ', True,WHITE)
    # 获取文字图像位置
    text_rect = textstart.get_rect()
    # 设置文字图像中心点
    text_rect.x = 700 # text_rect.centerx =820
    text_rect.y = 60 # text_rect.centery =70
    # 绘制内容
    screen.blit(textstart, text_rect)
    pass


# 停车场车辆信息列表
def parkCarInfo(screen):
    # 使用系统字体
    xtfont = pygame.font.SysFont('SimHei', 12)
    # 获取文档表信息
    #cars = pi_table[['carnumber', 'date', 'state']].values
    cars = pi_table[['carnumber', 'inorouttime', 'state']].values   #pi_table：从数据库中获取到的停车信息
    # 页面就绘制10辆车信息
    if len(cars) > 10:
        #cars = pd.read_excel(path + '停车场车辆表.xlsx', skiprows=len(cars) - 10, sheet_name='data').values
        cars = dbutil.getLast10ParkVehicle()
    # 动态绘制y点变量
    n=0
    # 循环文档信息
    for car in cars:
        n+=1
        # 车辆车号 车辆进入时间
        textstart = xtfont.render( str(car[0])+'       '+str(car[1]), True, WHITE)
        # 获取文字图像位置
        text_rect = textstart.get_rect()
        # 设置文字图像中心点
        text_rect.x = 710 # text_rect.centerx = 820
        text_rect.centery = 70+20*n
        # 绘制内容
        screen.blit(textstart, text_rect)
    pass


# # 绘制满预警提示内容到屏幕
# def warninginfo(screen, week_info):
#     # def text6(screen, week_info):
#     pygame.draw.rect(screen, YELLOW, ((2, 2), (640, 40)))
#     xtfont = pygame.font.SysFont('SimHei', 22)
#     textweek_day = xtfont.render(week_info, True, RED)
#     # 获取文字图像位置
#     text_rectw = textweek_day.get_rect()
#     # 设置文字图像中心点
#     text_rectw.centerx = 322
#     text_rectw.centery = 20
#     # 绘制内容
#     screen.blit(textweek_day, text_rectw)


# 历史信息 满预警信息，显示在视频上方
def screenTipInfo(screen, txt1, txt2, txt3):
    # 使用系统字体
    xtfont = pygame.font.SysFont('SimHei', 15)
    texttxt1 = xtfont.render(txt1, True, GREEN)
    # 获取文字图像位置
    text_rect = texttxt1.get_rect()
    # 设置文字图像中心点
    text_rect.centerx = 820
    text_rect.centery = 355 + 20
    # 绘制内容
    screen.blit(texttxt1, text_rect)

    texttxt2 = xtfont.render(txt2, True, GREEN)
    # 获取文字图像位置
    text_rect = texttxt2.get_rect()
    # 设置文字图像中心点
    text_rect.centerx = 820
    text_rect.centery = 355 + 40
    # 绘制内容
    screen.blit(texttxt2, text_rect)

    texttxt3 = xtfont.render(txt3, True, GREEN)
    # 获取文字图像位置
    text_rect = texttxt3.get_rect()
    # 设置文字图像中心点
    text_rect.centerx = 820
    text_rect.centery = 355 + 60
    # 绘制内容
    screen.blit(texttxt3, text_rect)

    # # 满预警
    # kcar = pi_info_table[pi_info_table['state'] == 2]
    # # kcars = kcar['date'].values
    # kcars = kcar['inorouttime'].values
    # # 周标记 0代表周一,  默认周一车位比较紧张。如果之前有出现过车位已满的情况，就取这一天的是星期几 作为比较忙的星期数。
    # week_number = 0
    # for k in kcars:
    #     week_number = timeutil.get_week_numbeer(k)
    #
    # # localtime = time.strftime('%Y-%m-%d %H:%M', time.localtime())
    # localtime = time.strftime('%Y-%m-%d %H:%M:%S', time.localtime())
    #
    # # 根据时间返回周标记 0代表周一
    # week_localtime = timeutil.get_week_numbeer(localtime)
    # if week_number == 0:
    #     if week_localtime == 6:
    #         warninginfo(screen, '根据数据分析，明天可能出现车位紧张的情况，请提前做好调度！')  # text6
    #     elif week_localtime == 0:
    #         warninginfo(screen, '根据数据分析，今天可能出现车位紧张的情况，请做好调度！')  # text6
    # else:
    #     if week_localtime + 1 == week_number:
    #         warninginfo(screen, '根据数据分析，明天可能出现车位紧张的情况，请提前做好调度！')  # text6
    #     elif week_localtime == week_number:
    #         warninginfo(screen, '根据数据分析，今天可能出现车位紧张的情况，请做好调度！')  # text6
    # pass

# 背景文图案：车辆出库信息、在库时间最长信息
# def text0(screen):
def outParkinfo(screen):
    xtfont = pygame.font.SysFont('SimHei', 15)
    # 重新开始按钮
    textstart = xtfont.render('出库车辆信息', True, GREEN)
    # 获取文字图像位置
    text_rect = textstart.get_rect()
    # 设置文字图像中心点 x，y坐标（文字多少，会导致文本中心点有区别）,
    text_rect.centerx = 695 #675
    text_rect.centery = 365
    # 绘制内容
    screen.blit(textstart, text_rect)
    cars = pi_table[['carnumber', 'inorouttime', 'state']].values
    if len(cars) > 0:
        longcar = cars[0][0]
        cartime = cars[0][1]
        # 使用系统字体
        xtfont = pygame.font.SysFont('SimHei', 15)
        # 转换当前时间 2018-12-11 16:18
        #localtime = time.strftime('%Y-%m-%d %H:%M', time.localtime())
        localtime = time.strftime('%Y-%m-%d %H:%M:%S', time.localtime())
        htime = timeutil.DtCalc(str(cartime), localtime)
        # 重新开始按钮
        textscar = xtfont.render("停车时间最长车辆：" + str(longcar), True, WHITE)
        texttime = xtfont.render("       停车时间：" + str(htime) + '小时', True, WHITE)
        # 获取文字图像位置
        text_rect1 = textscar.get_rect()
        text_rect2 = texttime.get_rect()
        # 设置文字图像中心点
        text_rect1.x = 650 # text_rect1.centerx = 820
        text_rect1.y = 300 # text_rect1.centery = 320
        text_rect2.x = 650 # text_rect2.centerx = 820
        text_rect2.y = 320 # text_rect2.centery = 335
        # 绘制内容
        screen.blit(textscar, text_rect1)
        screen.blit(texttime, text_rect2)
    pass


# #绘制收入统计图表区域
# def incomeInfo(screen):
#     # 计算price列 和
#     sum_price = pi_info_table['price'].sum()
#     # print(str(sum_price) + '元')
#     # 使用系统字体
#     xtfont = pygame.font.SysFont('SimHei', 20)
#     # 重新开始按钮
#     textstart = xtfont.render('共计收入：' + str(int(sum_price)) + '元', True, WHITE)
#     # 获取文字图像位置
#     text_rect = textstart.get_rect()
#     # 设置文字图像中心点
#     text_rect.centerx = 1200
#     text_rect.centery = 30
#     # 绘制内容
#     screen.blit(textstart, text_rect)
#     # 加载图像
#     image = pygame.image.load('file/income.png')
#     # 设置图片大小
#     image = pygame.transform.scale(image, (390, 430))
#     # 绘制月收入图表
#     screen.blit(image, (1000,50))

WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
BLUE = (0, 120, 215)
RED = (220, 20, 60)
YELLOW = (255, 255, 0)
# 一共有多少车位
Total =5

# 信息内容
txt1 = ''
txt2 = ''
txt3 = ''

#初始化日志配置
mylogger.config_log('file/ret.log')
# 后面可以使用info、debug等方法将打印输出到文件，替换print打印输出
logging.info('程序开始执行')

# 读取文件内容
# pi_info_table = pd.read_excel(path+'停车场信息表.xlsx', sheet_name='data')
pi_info_table = dbutil.getParkInfo()

#pi_table = pd.read_excel(path+'停车场车辆表.xlsx', sheet_name='data')
pi_table = dbutil.getParkVehicle()  #从数据库中获取停车信息
cars = pi_table[['carnumber', 'inorouttime', 'state']].values
# 已进入车辆数量
carn =len(cars)
print(cars)

# pygame初始化
pygame.init()

# 设置窗体名称
pygame.display.set_caption('智能停车场车牌识别计费系统')
# 图标
ic_launcher = pygame.image.load('file/icon.jpg')
# 设置图标
pygame.display.set_icon(ic_launcher)
# 设置窗体大小
size = 1000, 484
screen=pygame.display.set_mode(size)
# 设置背景颜色
DARKBLUE = (73, 119, 142)
BG = DARKBLUE  # 指定背景颜色
screen.fill(BG)

#检查摄像头
try:
    cam = cv2.VideoCapture(0)
except:
    # print('请连接摄像头')
    logging.ERROR('请连接摄像头')

# 月收入统计分析界面开关
income_switch = False

# 设置帧率（屏幕每秒刷新的次数）
FPS = 60
# 游戏循环帧率设置
clock = pygame.time.Clock()

Running =True
while Running:
    # 从摄像头读取图片
    sucess, img = cam.read()
    # cv2.imshow("frame", img)
    # if cv2.waitKey(1) & 0xFF == ord('q'):
    #     break
    # 保存图片到本地目录
    cv2.imwrite('file/temp.jpg', img)
    # 加载图像到显示窗口
    image = pygame.image.load('file/temp.jpg')
    # 设置图片大小,返回一个surface对象（image）
    image = pygame.transform.scale(image, (640, 480))
    # 绘制视频画面，blit函数：将image绘制在screen上，第二个参数表示图片左上角的xy坐标
    screen.blit(image, (2, 2))

    # 背景设置、线条与框的布局、tip信息
    backgroundLayout(screen)
    # 停车场信息表头
    parklistHead(screen)
    # 停车场车辆信息
    parkCarInfo(screen)
    # #绘制提示信息
    screenTipInfo(screen,txt1,txt2,txt3)
    # 出库车辆信息、最长停车信息
    outParkinfo(screen)  #text0(screen)

    # 创建识别按钮
    button_go = btn.Button(screen, (640, 480), 150, 60, BLUE, WHITE, "识别", 25)
    # 绘制创建的按钮
    button_go.draw_button()

    # # 创建分析按钮
    # button_go1 = btn.Button(screen, (990, 480), 100, 40, BLUE, WHITE, "收入统计", 18)
    # # 绘制创建的按钮
    # button_go1.draw_button()
    #
    # # 判断是否开启了收入统计按钮
    # if income_switch:
    #     # 开启时候绘制页面
    #     incomeInfo(screen)
    #     pass
    # else:
    #     pass

    for event in pygame.event.get():
        # 关闭页面游戏退出
        if event.type == pygame.QUIT:
            # 退出
            pygame.quit()
            # 关闭摄像头
            cam.release()
            exit()

        # 判断点击
        elif event.type == pygame.MOUSEBUTTONDOWN:
            # 输出鼠标点击位置
            # print(str(event.pos[0]) + ':' + str(event.pos[1]))
            #`event.pos` 是一个元组，包含鼠标点击位置的 x 和 y 坐标
            if 492 <= event.pos[0] and event.pos[0] <= 642 \
                    and 422 <= event.pos[1] and event.pos[1] <= 482:
                logging.info('点击识别,开始识别...')
                # 获取车牌
                carnumber = ocrutil.getcn()
                logging.info("识别车牌信息："+str(carnumber))
                # 转换当前时间 2018-12-11 16:18
                localtime = time.strftime('%Y-%m-%d %H:%M:%S', time.localtime())

                # 获取车牌号列数据
                carsk = pi_table['carnumber'].values

                # 判断当前识别得车是否为停车场车辆
                if carnumber in carsk:  #如果已经停车，认为是出库
                    txt1 = '车牌号： ' + carnumber
                    # 时间差
                    y = 0
                    # 获取行数用
                    kcar = 0
                    # 获取文档内容
                    # cars = pi_table[['carnumber', 'date', 'state']].values
                    cars = pi_table[['carnumber', 'inorouttime', 'state']].values
                    # 循环数据



                    for car in cars:
                        # 判断当前车辆根据当前车辆获取时间
                        if carnumber == car[0]:
                            # 计算时间差 0，1，2...
                            # y = timeutil.DtCalc(car[1], localtime)
                            y = timeutil.DtCalc(str(car[1]), localtime)
                            break
                        # 行数+1
                        kcar = kcar + 1
                    # 判断停车时间 如果时间
                    if y == 0:
                        y = 1
                    txt2 = '停车费：' + str(3 * y) + '元'
                    txt3 = '出停车场时间：' + localtime
                    # 删除停车场车辆表信息


                    pi_table = pi_table.drop(pi_table[pi_table['carnumber']==carnumber].index, axis=0)

                    # 更新停车场信息
                    pi_info_table = pi_info_table._append({'carnumber': carnumber,
                                                          'inorouttime': localtime,
                                                          'price': 3 * y,
                                                          'state': 1}, ignore_index=True)
                    # 删除停车场车辆表信息 --- 同步到数据库
                    dbutil.DeleteParkVehicle(carnumber)

                    # 更新停车场信息 --同步到数据库
                    dbutil.insertParkInfo(carnumber, localtime, 1, 3 * y)

                    # #保存信息更新xlsx文件
                    # DataFrame(pi_table).to_excel(path + '停车场车辆表' + '.xlsx',
                    #                             sheet_name='data', index=False, header=True)
                    # DataFrame(pi_info_table).to_excel(path + '停车场信息表' + '.xlsx',
                    #                                  sheet_name='data', index=False, header=True)

                    # 停车场车辆
                    carn -= 1
                else:                   #如果未停车，认为是入库
                    if carn < Total:  #车位充足 操作停车场信息表和停车场车辆表
                        # 添加信息到 停车场车辆表
                        pi_table = pi_table._append({'carnumber': carnumber,
                                                    'inorouttime': localtime,
                                                    'state': 0}, ignore_index=True)
                        dbutil.insertParkVehicle(carnumber, localtime, 0, None)

                        # state等于0得时候为 停车场有车位进入停车场，加入到停车场信息表
                        pi_info_table = pi_info_table._append({'carnumber': carnumber,
                                                              'inorouttime': localtime,
                                                              'state': 0}, ignore_index=True)
                        dbutil.insertParkInfo(carnumber, localtime, 0, None)

                        # 车辆数量+1
                        carn += 1
                        # 有停车位提示信息
                        txt1 = '车牌号： ' + str(carnumber)
                        txt2 = '有空余车辆，可以进入停车场'
                        txt3 = '进停车场时间：' + str(localtime)

                    else:
                        # 操作停车场信息表： 状态为 没有成功停车，状态用2表示。
                        # state等于2得时候为 停车场没有车位的时候
                        pi_info_table = pi_info_table._append({'carnumber': carnumber,
                                                              'inorouttime': localtime,
                                                              'state': 2}, ignore_index=True)
                        dbutil.insertParkInfo(carnumber, localtime, 2, None)
                        txt1 = '车牌号： ' + carnumber
                        txt2 = '没有空余车位，不可以进入停车场'
                        txt3 = '时间：' + localtime

            # elif 890 <= event.pos[0] and event.pos[0] <= 990 \
            #         and 440 <= event.pos[1] and event.pos[1] <= 480:
            #     print('分析统计按钮')
            #     if income_switch:
            #         income_switch = False
            #         # 设置窗体大小
            #         size = 1000, 484
            #         screen = pygame.display.set_mode(size)
            #         screen.fill(BG)
            #     else:
            #         income_switch = True
            #         # 设置窗体大小
            #         size = 1400, 484
            #         screen = pygame.display.set_mode(size)
            #         screen.fill(BG)
            #
            #         # 筛选数据
            #         datas = dbutil.getParkInfo()
            #         datas = datas.dropna(subset = ['price','state'])#如果price或state没有值，则去除该记录
            #
            #         datas['inorouttime'] = [datetime.datetime.strftime(x, '%Y-%m-%d') for x in datas['inorouttime']]
            #         groupdata = datas.groupby('inorouttime').sum().reset_index()
            #         print(groupdata)
            #         # 设置字体可以显示中文
            #         plt.rcParams['font.sans-serif'] = ['SimHei']
            #         # # 设置生成柱状图图片大小
            #         plt.figure(figsize=(3, 4))
            #         # # 设置柱状图属性 attr为x轴内容 v1为x轴内容相对的数据
            #         plt.plot(groupdata['inorouttime'], groupdata['price'], 0.2, color="green")
            #         # # 设置柱状图标题
            #         plt.title("收入统计")
            #         # # 设置y轴范围
            #         #plt.ylim((0, max(groupdata['price']) + 50))
            #         # # 生成图片
            #         plt.savefig('file/income.png')
            #         #plt.show()

    pygame.display.flip()
    # 控制游戏最大帧率为 60
    clock.tick(FPS)
    time.sleep(1)


>>>>>>> 145f8fb3d29137a7bbea8d816664c26791275194
