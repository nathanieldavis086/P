#! /bin/bash
#LTF
#GiG

#takes IP address range along last octet and port, gives all IP addresses with that port open

echo "Enter starting IP address: "
read FirstIP

echo "Enter last octet of last IP: "
read LastOctet

echo "Enter the port you wish to scan for: "
read port

nmap -sT $FirstIP-$LastOctet -p $port >/dev/null -oG MySQLscan

cat MySQLscan | grep open > MySQLscan2

cat MySQLscan2

