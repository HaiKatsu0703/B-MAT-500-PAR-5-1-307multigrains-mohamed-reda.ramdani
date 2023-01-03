##
## EPITECH PROJECT, 2022
## 307multigrains [WSL: Ubuntu-22.04]
## File description:
## error_handling
##

def display_usage():
    print("USAGE\n"
          "\t./307multigrains n1 n2 n3 n4 po pw pc pb ps\n"
          "\nDESCRIPTION\n"
          "\tn1\tnumber of tons of fertilizer F1\n"
          "\tn2\tnumber of tons of fertilizer F2\n"
          "\tn3\tnumber of tons of fertilizer F3\n"
          "\tn4\tnumber of tons of fertilizer F4\n"
          "\tpo\tprice of one unit of oat\n"
          "\tpw\tprice of one unit of wheat\n"
          "\tpc\tprice of one unit of corn\n"
          "\tpb\tprice of one unit of barley\n"
          "\tps\tprice of one unit of so")
    exit(0)


def get_nb_type(type, int):
    try:
        type(int)
        status = True
    except:
        status = False
    return status


def args_handling(argv):

    if len(argv) == 2 and (argv[1] == "-h" or argv[1] == "-help"):
        return display_usage()
    if len(argv) != 10:
        raise TypeError
    for i in range(1, len(argv)):
        if get_nb_type(int, argv[i]) == False:
            raise TypeError