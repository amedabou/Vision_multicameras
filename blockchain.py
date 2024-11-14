from block import block 
import datetime
import hashlib
#On crée notre liste avec le premier block (connu sous le nom de genesis block,
#qui est le block d'origine)

###########################################################################
data = "DATA"

############################################################################

block_chain=[block.create_genesis_block()]

print("le block genesis a ete cree !")
print("Hash:%s"% block_chain[-1].hash)

#On va créer par exemple 10 blocks, chaque nouveau block est ajouté au dernier

num_blocks_to_add=10

for i in range(1,num_blocks_to_add+1):
    block_chain.append(block(block_chain[-1].hash,data,datetime.datetime.now()))


    print("Block #%d a ete cree"% i)
    print("Block #%d hash: %s"% (i,block_chain[i].hash))
    print("Block #%d a pour data %s  "%(i,block_chain[i].data))


