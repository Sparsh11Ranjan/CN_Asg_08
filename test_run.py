from router import Router
from scheduler import Packet, fifo_scheduler, priority_scheduler
from ip_utils import ip_to_binary, get_network_prefix

def test_part1():
    assert ip_to_binary("192.168.1.1") == "11000000101010000000000100000001"
    assert get_network_prefix("200.23.16.0/23") == ip_to_binary("200.23.16.0")[:23]
    print("[Part 1] OK")

def test_part2():
    routes = [
        ("223.1.1.0/24", "Link 0"),
        ("223.1.2.0/24", "Link 1"),
        ("223.1.3.0/24", "Link 2"),
        ("223.1.0.0/16", "Link 4 (ISP)"),
    ]
    r = Router(routes)
    assert r.route_packet("223.1.2.5") == "Link 1"
    assert r.route_packet("223.1.250.1") == "Link 4 (ISP)"
    assert r.route_packet("198.51.100.1") == "Default Gateway"
    print("[Part 2] OK")

def test_part3():
    arrivals = [
        Packet("S","D","Data Packet 1",2),
        Packet("S","D","Data Packet 2",2),
        Packet("S","D","VOIP Packet 1",0),
        Packet("S","D","Video Packet 1",1),
        Packet("S","D","VOIP Packet 2",0),
    ]
    assert [p.payload for p in fifo_scheduler(arrivals)] == \
           ["Data Packet 1","Data Packet 2","VOIP Packet 1","Video Packet 1","VOIP Packet 2"]
    assert [p.payload for p in priority_scheduler(arrivals)] == \
           ["VOIP Packet 1","VOIP Packet 2","Video Packet 1","Data Packet 1","Data Packet 2"]
    print("[Part 3] OK")

if __name__ == "__main__":
    test_part1(); test_part2(); test_part3()
    print("All tests passed 🎉")
