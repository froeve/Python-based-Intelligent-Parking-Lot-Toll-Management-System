<<<<<<< HEAD
import logging
#logging提供了通用的日志系统
from logging.handlers import TimedRotatingFileHandler
#https://blog.csdn.net/qq_40558166/article/details/107759034

def config_log(file_path, is_debug=False, when="D"):
    """
    日志方法
    :param file_path: 日志路径及文件
    :param is_debug: 级别
    :param when: 按照规则切分
    """
    if is_debug:
        fmt = '[%(asctime)s]-%(filename)s-%(lineno)d:%(message)s'   #设置日志输出格式
    else:
        fmt = '[%(asctime)s]-%(filename)s-%(lineno)d:%(message)s'

    log = logging.getLogger('')  #创建一个日志记录器
    fileTimeHandler = TimedRotatingFileHandler(file_path, when, 1, 3)   #将日志写入指定的文件
    fileTimeHandler.suffix = "%Y%m%d"  #指定日志文件的后缀
    fileTimeHandler.setFormatter(logging.Formatter(fmt))  #设置日志文件的格式
    logging.basicConfig(level=logging.INFO, format=fmt)  #basicConfig指定日志的级别、格式等
    log.addHandler(fileTimeHandler)   #将指定的处理器 fileTimeHandler 添加到此记录器
    logging.getLogger("elasticsearch").setLevel(logging.WARNING)  # 设置es的日志

if __name__ == '__main__':
    config_log('1ogtest.log')
    logging.info('hello world')
=======
import logging
#logging提供了通用的日志系统
from logging.handlers import TimedRotatingFileHandler
#https://blog.csdn.net/qq_40558166/article/details/107759034

def config_log(file_path, is_debug=False, when="D"):
    """
    日志方法
    :param file_path: 日志路径及文件
    :param is_debug: 级别
    :param when: 按照规则切分
    """
    if is_debug:
        fmt = '[%(asctime)s]-%(filename)s-%(lineno)d:%(message)s'   #设置日志输出格式
    else:
        fmt = '[%(asctime)s]-%(filename)s-%(lineno)d:%(message)s'

    log = logging.getLogger('')  #创建一个日志记录器
    fileTimeHandler = TimedRotatingFileHandler(file_path, when, 1, 3)   #将日志写入指定的文件
    fileTimeHandler.suffix = "%Y%m%d"  #指定日志文件的后缀
    fileTimeHandler.setFormatter(logging.Formatter(fmt))  #设置日志文件的格式
    logging.basicConfig(level=logging.INFO, format=fmt)  #basicConfig指定日志的级别、格式等
    log.addHandler(fileTimeHandler)   #将指定的处理器 fileTimeHandler 添加到此记录器
    logging.getLogger("elasticsearch").setLevel(logging.WARNING)  # 设置es的日志

if __name__ == '__main__':
    config_log('1ogtest.log')
    logging.info('hello world')
>>>>>>> 145f8fb3d29137a7bbea8d816664c26791275194
    logging.info('程序开始执行...')