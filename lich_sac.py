from ctdl import LinkedStack
from tien_sac import chuan_hoa_bien_so


class LichSac:
    def __init__(self):
        self.ds_lich = []
        self._lich_su = LinkedStack()
        self._lam_lai = LinkedStack()

    def dat_lich(self, bien_so_text):
        bs = chuan_hoa_bien_so(bien_so_text)
        if bs in self.ds_lich:
            raise ValueError("Xe đã có lịch sạc")
        self.ds_lich.append(bs)
        self._lich_su.push(("dat", bs))
        self._lam_lai.clear()
        return bs

    def huy_lich(self, bien_so_text):
        bs = chuan_hoa_bien_so(bien_so_text)
        if bs not in self.ds_lich:
            return False
        vi_tri = self.ds_lich.index(bs)
        self.ds_lich.pop(vi_tri)
        self._lich_su.push(("huy", bs, vi_tri))
        self._lam_lai.clear()
        return True

    def hoan_tac(self):
        if self._lich_su.is_empty():
            return None
        thao_tac = self._lich_su.pop()
        loai = thao_tac[0]
        bs = thao_tac[1]
        if loai == "dat":
            if bs in self.ds_lich:
                self.ds_lich.remove(bs)
        elif loai == "huy":
            vi_tri = thao_tac[2]
            self.ds_lich.insert(vi_tri, bs)
        self._lam_lai.push(thao_tac)
        return bs

    def lam_lai(self):
        if self._lam_lai.is_empty():
            return None
        thao_tac = self._lam_lai.pop()
        loai = thao_tac[0]
        bs = thao_tac[1]
        if loai == "dat":
            self.ds_lich.append(bs)
        elif loai == "huy":
            vi_tri = thao_tac[2]
            if vi_tri < len(self.ds_lich) and self.ds_lich[vi_tri] == bs:
                self.ds_lich.pop(vi_tri)
            elif bs in self.ds_lich:
                self.ds_lich.remove(bs)
        self._lich_su.push(thao_tac)
        return bs
