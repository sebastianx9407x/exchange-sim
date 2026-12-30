#include <iostream>
#include <netdb.h>
#include <ostream>
#include <string>
#include <string_view>
#include <sys/socket.h>
#include <sys/types.h>

int getAdressInfo(std::string_view hostname, std::string_view host);

int main(int argc, char* argv[]) {
    std::string hostname{};
    std::string http{"http"};
    getAdressInfo(hostname, http);
    return 0;
}

int getAdressInfo(std::string_view node, std::string_view port) {

    addrinfo hints;
    memset(&hints, 0, sizeof(hints));
    addrinfo* addrinfoResult;
    hints.ai_family   = PF_INET6;
    hints.ai_socktype = SOCK_STREAM;

    if (int error =
            getaddrinfo(node.cbegin(), port.cbegin(), &hints, &addrinfoResult);
        error != 0) {
        std::cout << error << std::endl;
    }

    char ip6[INET6_ADDRSTRLEN]; // space to hold the IPv6 string

    std::cout << "addrinfo.ai_family = " << addrinfoResult->ai_family
              << std::endl;

    inet_ntop(
        AF_INET6, &(addrinfoResult->ai_addr->sa_data), ip6, INET6_ADDRSTRLEN
    );
    freeaddrinfo(addrinfoResult);
    return 0;
}
