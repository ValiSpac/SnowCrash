 __
```
$ cat /etc/passwd
flag01:42hDRfypTqqnw:3001:3001::/home/flag/flag01:/bin/bash
```
__
copy hash and use john the ripper on kali VM to crack it.
Identify the hashcat mode;
```
┌──(kali㉿kali)-[~/42/SnowCrash/level00]
└─$ hashid -m 42hDRfypTqqnw
Analyzing '42hDRfypTqqnw'
[+] DES(Unix) [Hashcat Mode: 1500]
[+] Traditional DES [Hashcat Mode: 1500]
[+] DEScrypt [Hashcat Mode: 1500]
```

__
```
┌──(kali㉿kali)-[~/42/SnowCrash/level01]
└─$ hashcat -a 0 -m 1500 hash.txt /usr/share/wordlists/john.lst 
hashcat (v6.2.6) starting
°
°
42hDRfypTqqnw:abcdefg  
```


