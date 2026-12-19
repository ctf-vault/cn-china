## java数据库组件安全

> JDBC（Java Database Connectivity）是Java连接数据库的标准API。使用MySQL JDBC时，需先导入驱动，然后通过以下步骤操作：加载驱动，建立与MySQL的连接（指定URL、用户名、密码），创建Statement或PreparedStatement对象，执行SQL查询，处理返回的结果集，最后关闭所有资源。URL格式通常为jdbc:mysql://主机:端口/数据库名。来测试一下这个连接服务是否存在安全问题吧。（题目不出网）
>
> （本题下发后，请通过http访问相应的ip和port，例如 nc ip port ，改为http://ip:port/）