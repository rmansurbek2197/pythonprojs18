class RSA:
    def __init__(self):
        self.p = 0
        self.q = 0
        self.n = 0
        self.phi = 0
        self.e = 0
        self.d = 0

    def generate_keypair(self, p, q):
        self.p = p
        self.q = q
        self.n = p * q
        self.phi = (p - 1) * (q - 1)
        self.e = self.find_e(self.phi)
        self.d = self.find_d(self.e, self.phi)

    def find_e(self, phi):
        e = 2
        while self.gcd(e, phi) != 1:
            e += 1
        return e

    def find_d(self, e, phi):
        d = 1
        while (d * e) % phi != 1:
            d += 1
        return d

    def gcd(self, a, b):
        if b == 0:
            return a
        else:
            return self.gcd(b, a % b)

    def encrypt(self, message):
        encrypted = [pow(ord(char), self.e, self.n) for char in message]
        return encrypted

    def decrypt(self, encrypted):
        decrypted = [chr(pow(char, self.d, self.n)) for char in encrypted]
        return ''.join(decrypted)


def main():
    rsa = RSA()
    rsa.generate_keypair(61, 53)
    message = "Hello, World!"
    encrypted = rsa.encrypt(message)
    decrypted = rsa.decrypt(encrypted)
    print("Message: ", message)
    print("Encrypted: ", encrypted)
    print("Decrypted: ", decrypted)


if __name__ == "__main__":
    main()