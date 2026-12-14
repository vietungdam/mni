from collections import deque
from ctdl import LinkedQueue
from tien_sac import chuan_hoa_bien_so


class TramSac:
    def __init__(self):
        self.hang_uu_tien = LinkedQueue()
        self.hang_thuong = LinkedQueue()
        self.gan_day = deque(maxlen=5)
        self._dem_uu_tien_lien_tiep = 0

    def xe_den(self, bien_so_text, pin_text):
        bs = chuan_hoa_bien_so(bien_so_text)
        try:
            if isinstance(pin_text, bool):
                raise ValueError()
            pin = int(str(pin_text).strip())
        except (ValueError, TypeError):
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")

        if pin < 0 or pin > 100:
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")

        if bs in self.hang_uu_tien.to_list() or bs in self.hang_thuong.to_list():
            raise ValueError("Xe đã có trong hàng chờ")

        if pin < 20:
            self.hang_uu_tien.enqueue(bs)
            return ("uu_tien", bs)
        else:
            self.hang_thuong.enqueue(bs)
            return ("thuong", bs)

    def goi_xe(self):
        if self.hang_uu_tien.is_empty() and self.hang_thuong.is_empty():
            return None

        if not self.hang_uu_tien.is_empty():
            if self._dem_uu_tien_lien_tiep >= 3 and not self.hang_thuong.is_empty():
                bs = self.hang_thuong.dequeue()
                self._dem_uu_tien_lien_tiep = 0
            else:
                bs = self.hang_uu_tien.dequeue()
                self._dem_uu_tien_lien_tiep += 1
        else:
            bs = self.hang_thuong.dequeue()
            self._dem_uu_tien_lien_tiep = 0

        self.gan_day.append(bs)
        return bs

    def roi_hang(self, bien_so_text):
        bs = chuan_hoa_bien_so(bien_so_text)
        if self.hang_uu_tien.roi_hang(bs):
            return True
        if self.hang_thuong.roi_hang(bs):
            return True
        return False

    def so_xe_cho(self):
        return (self.hang_uu_tien.size(), self.hang_thuong.size())
