from dataclasses import dataclass
from typing import List

@dataclass
class Packet:
    source_ip: str
    dest_ip: str
    payload: str
    priority: int  # 0 = High, 1 = Medium, 2 = Low

def fifo_scheduler(packet_list: List[Packet]) -> List[Packet]:
    """
    First-Come, First-Served: return in arrival order.
    """
    return list(packet_list)

def priority_scheduler(packet_list: List[Packet]) -> List[Packet]:
    """
    Higher priority (smaller number) first.
    Stable within same priority (preserve arrival order).
    """
    # Python's sort is stable, so sort by priority key only.
    return sorted(packet_list, key=lambda p: p.priority)

# Self-test (optional)
if __name__ == "__main__":
    arrivals = [
        Packet("10.0.0.1", "10.0.0.2", "Data Packet 1", priority=2),
        Packet("10.0.0.1", "10.0.0.3", "Data Packet 2", priority=2),
        Packet("10.0.0.1", "10.0.0.4", "VOIP Packet 1", priority=0),
        Packet("10.0.0.1", "10.0.0.5", "Video Packet 1", priority=1),
        Packet("10.0.0.1", "10.0.0.6", "VOIP Packet 2", priority=0),
    ]
    fifo_out = [p.payload for p in fifo_scheduler(arrivals)]
    prio_out = [p.payload for p in priority_scheduler(arrivals)]

    assert fifo_out == ["Data Packet 1", "Data Packet 2", "VOIP Packet 1", "Video Packet 1", "VOIP Packet 2"]
    assert prio_out == ["VOIP Packet 1", "VOIP Packet 2", "Video Packet 1", "Data Packet 1", "Data Packet 2"]
    print("Scheduler tests passed.")
