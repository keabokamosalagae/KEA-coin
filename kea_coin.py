import hashlib
import json
import time

MAX_SUPPLY = 40_000_000

def sha256d(data):
    first = hashlib.sha256(data).digest()
    return hashlib.sha256(first).hexdigest()

class Block:
    def __init__(self, index, previous_hash, data):
        self.index = index
        self.timestamp = int(time.time())
        self.previous_hash = previous_hash
        self.data = data
        self.nonce = 0
        self.hash = ""

    def calculate_hash(self):
        block_data = json.dumps({
            "index": self.index,
            "timestamp": self.timestamp,
            "previous_hash": self.previous_hash,
            "data": self.data,
            "nonce": self.nonce
        }, sort_keys=True).encode()

        return sha256d(block_data)

    def mine(self):
        while True:
            self.hash = self.calculate_hash()

            if self.hash.startswith("000"):
                print("KEA block mined:", self.hash)
                break

            self.nonce += 1

class KEABlockchain:
    def __init__(self):
        self.chain = []
        self.create_genesis()

    def create_genesis(self):
        genesis = Block(0, "0" * 64, "KEA Genesis Block")
        genesis.mine()
        self.chain.append(genesis)

    def add_block(self, data):
        previous = self.chain[-1]
        block = Block(len(self.chain), previous.hash, data)
        block.mine()
        self.chain.append(block)

    def verify(self):
        for i, block in enumerate(self.chain):
            if block.hash != block.calculate_hash():
                return False

            if i > 0:
                if block.previous_hash != self.chain[i-1].hash:
                    return False

        return True

if __name__ == "__main__":
    kea = KEABlockchain()
    kea.add_block("First KEA transaction test")
    print("KEA blockchain valid:", kea.verify())