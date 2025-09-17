import MySQLdb
try:
    conn = MySQLdb.connect(
        host="localhost",
        user="root",
        passwd="root",
        db="mysql"  # 测试连接系统库
    )
    print("✅ 连接成功")
    print("服务器版本:", conn.get_server_info())
    conn.close()
except Exception as e:
    print(f"❌ 连接失败: {e}")