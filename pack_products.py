import time

product_list = [
["sponge", 5],
["bishop",10],
["decahedron",15],
["witch hat",20],
["upsidedown bowl",25]
]

def pack_products(products_list):
    for i in (product_list):
        current_product = (i[0])
        time.sleep(1)
        print(i[0])

        if current_product == "sponge":
            #run arm movement for sponge
            print("worked")
        elif current_product == "bishop":
            #run arm movement for bishop
            print("worked")
        elif current_product == "decahedron":
            #run arm movement for decahedron
            print("worked")
        elif current_product == "witch hat":
            #run arm movement for witch hat
            print("worked")
        elif current_product == "upsidedown bowl":
            #run arm movement for decahedron
            print("worked")

        else:
            print("Product destination not found :(")

pack_products(product_list)


