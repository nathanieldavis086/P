#! /bin/bash

#takes in range of IP addresses but specific to Microsoft's SQL server database

echo "Hullo! Please enter your desired starting IP address: "
read firstIP

echo "Now, if you please, enter the last octet of your desired ending IP address: "
read lastOctet

nmap -sT $firstIP-$lastOctet -p 1433 >/dev/null -oG MicrosoftScan

cat MicrosoftScan | grep open > MicrosoftScanResults

cat MicrosoftScanResults
