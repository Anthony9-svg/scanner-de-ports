#include <sys/select.h>
#include <sys/socket.h>
#include <netinet/in.h>
#include <arpa/inet.h>
#include <stdlib.h>
#include <unistd.h>
#include <stdio.h>
#include <string.h>
#include <fcntl.h>
#include <errno.h>
#include <stdatomic.h>


static atomic_int stop_flag = 0;

void set_stop_flag(int val) {
    atomic_store(&stop_flag, val);
}

int get_stop_flag(void) {
    return atomic_load(&stop_flag);
}

int* fonction(int debut, int fin, char* ip, int timeout)
{
    int* a = malloc(sizeof(int));
    struct sockaddr_in remote;

    memset(&remote, 0, sizeof(remote));
    remote.sin_family = AF_INET;
    inet_pton(AF_INET, ip, &remote.sin_addr);

    int cmpt = 0;

    for (int i = debut; i < fin; i++)
    {
        if (atomic_load(&stop_flag))
        {
            a = realloc(a, (cmpt + 1) * sizeof(int));
            a[cmpt] = -1;
            return a;
        }

        int sfd = socket(AF_INET, SOCK_STREAM, 0);
        if (sfd < 0) continue;

        fcntl(sfd, F_SETFL, O_NONBLOCK);

        remote.sin_port = htons(i);
        int ret = connect(sfd, (struct sockaddr*)&remote, sizeof(struct sockaddr_in));

        if (ret < 0 && errno == EINPROGRESS)
        {
            fd_set wfds;
            FD_ZERO(&wfds);
            FD_SET(sfd, &wfds);

            struct timeval tv = { .tv_sec = 0, .tv_usec = timeout };
            ret = select(sfd + 1, NULL, &wfds, NULL, &tv);

            if (ret > 0)
            {
                int so_error;
                socklen_t len = sizeof(so_error);
                getsockopt(sfd, SOL_SOCKET, SO_ERROR, &so_error, &len);
                ret = (so_error == 0) ? 0 : -1;
            }
            else
            {
                ret = -1;
            }
        }

        if (ret == 0)
        {
            printf("Ok pour %d\n", i);
            a = realloc(a, (cmpt + 2) * sizeof(int));
            a[cmpt] = i;
            cmpt++;
        }

        close(sfd);
    }

    a = realloc(a, (cmpt + 1) * sizeof(int));
    a[cmpt] = -1;
    return a;
}

void freeing(int* a)
{
    free(a);
}