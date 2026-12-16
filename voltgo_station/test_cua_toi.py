from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def phai_bao_loi(loai_loi, thong_bao, ham):
    try:
        ham()
    except loai_loi as loi:
        assert thong_bao in str(loi)
    else:
        assert False, "Hàm không báo lỗi như mong đợi"
    
    
def test_queue_rong_va_ngoai_le():
    q = LinkedQueue()
    assert q.is_empty is True
    assert q.size == 0
    assert q.head is None
    assert q.tail is None
    
    phai_bao_loi(IndexError, "hàng đợi rỗng", q.dequeue)
    phai_bao_loi(IndexError, "hàng đợi rỗng", q.peek)
    
        
def test_queue_fifo_va_lay_het_roi_them_lai():
    q = LinkedQueue()
    q.enqueue("A")
    q.enqueue("B")
    q.enqueue("C")
    
    assert q.dequeue() == "A"
    assert q.dequeue() == "B"
    assert q.dequeue() == "C"
    assert q.is_empty is True
    
    q.enqueue("D")
    assert q.peek() == "D"
    assert q.size == 1
    assert q.dequeue() == "D"
    assert q.is_empty is True
    

def test_stack_rong_va_ngoai_le():
    s = LinkedStack()
    assert s.is_empty() is True
    assert s.size == 0
    assert s.head is None
    
    phai_bao_loi(IndexError, "ngăn xếp rỗng", s.pop)
    phai_bao_loi(IndexError, "ngăn xếp rỗng", s.peek)
    
    
def test_stack_lifo():
    s = LinkedStack()
    s.push("A")
    s.push("B")
    s.push("C")

    assert s.pop() == "C"
    assert s.pop() == "B"
    assert s.pop() == "A"
    assert s.is_empty() is True
    assert s.size == 0
    

    
    