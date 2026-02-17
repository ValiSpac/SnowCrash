__
```
find / -user flag00 2>/dev/null
```
Find from the root folder all files owned by user flag00 and redirect stderr to /dev/null
```
level00@SnowCrash:~$ find / -user flag00 2> /dev/null
/usr/sbin/john
/rofs/usr/sbin/john
```

__
```
level00@SnowCrash:~$ cat /usr/sbin/john
cdiiddwpgswtgt
```

__
deceifered password with cesars agorithm :
`nottoohardhere`

