class Missing(Exception):
    def __init__(self, message="Kayıt bulunamadı"):#self hatanın kendisi
        super().__init__(message)

class Duplicate(Exception):
    def __init__(self, message="Bu kayıt zaten mevcut"):
        super().__init__(message)
      
class Wrong_Entry(Exception):
    def __init__(self, message="Bu kullanıcı ismi veya şifresi yanlış"):
        super().__init__(message)