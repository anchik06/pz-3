class CodeDescriptor:
    def __init__(self, code_type, shift=0):
        self.code_type = code_type
        self.shift = shift

    def __get__(self, instance, owner):
        return self

    def encrypt(self, text):
        if self.code_type == 'cesar':
            return self._cesar_encrypt(text, self.shift)
        elif self.code_type == 'atbash':
            return self._atbash_encrypt(text)
        else:
            raise ValueError("такого шифра нет")

    def decrypt(self, text):
        if self.code_type == 'cesar':
            return self._cesar_encrypt(text, -self.shift)
        elif self.code_type == 'atbash':
            return self._atbash_encrypt(text)
        else:
            raise ValueError("такого шифра нет")

    def _cesar_encrypt(self, text, shift):
        result = ''
        for sim in text:
            #проверяем является ли символ вообще буквой
            if sim.isalpha():
                #используем здесь ASCII
                base = ord('A') if sim.isupper() else ord('a')
                result += chr((ord(sim) - base + shift) % 26 + base)
            else:
                result += sim
        return result

    def _atbash_encrypt(self, text):
        result = ''
        for sim in text:
            if sim.isalpha():
                # и здесь ASCII
                base = ord('A') if sim.isupper() else ord('a')
                result += chr(ord('z') - (ord(sim.lower()) - ord('a'))) if sim.islower() else chr(ord('Z') - (ord(sim) - ord('A')))
            else:
                result += sim
        return result


class Code:
    cesar = CodeDescriptor('cesar', shift=3)
    atbash = CodeDescriptor('atbash')


if __name__ == "__main__":
    msg = "please give one hundred points "

    enc_cesar = Code.cesar.encrypt(msg)
    dec_cesar = Code.cesar.decrypt(enc_cesar)

    enc_atbash = Code.atbash.encrypt(msg)
    dec_atbash = Code.atbash.decrypt(enc_atbash)

    print("Исходное сообщение:", msg)
    print("Цезарь (зашифровано):", enc_cesar)
    print("Цезарь (расшифровано):", dec_cesar)
    print("Атбаш (зашифровано):", enc_atbash)
    print("Атбаш (расшифровано):", dec_atbash)