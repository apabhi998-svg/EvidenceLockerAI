import hashlib
import time

class Block:

    def __init__(self,index,data,previous_hash):

        self.index=index
        self.timestamp=time.time()
        self.data=data
        self.previous_hash=previous_hash
        self.hash=self.create_hash()

    def create_hash(self):

        block_string=str(self.index)+str(self.timestamp)+str(self.data)+self.previous_hash

        return hashlib.sha256(block_string.encode()).hexdigest()


class Blockchain:

    def __init__(self):

        self.chain=[self.create_genesis()]

    def create_genesis(self):

        return Block(0,"Genesis","0")

    def add_block(self,data):

        prev=self.chain[-1]

        block=Block(len(self.chain),data,prev.hash)

        self.chain.append(block)

        return block.hash