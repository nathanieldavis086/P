#! /bin/bash
#LTF
#GiG

#scans for port 3306(mysql)
#-sT option is more visible and easier to log than its cousin -sS

nmap -sT 192.168.1.96/24 -p 3306 >/dev/null -oG MySQLscan

cat MySQLscan | grep open > MySQLscan2

cat MySQLscan2


