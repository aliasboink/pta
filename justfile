check:
    bean-check main.beancount

fava:
    fava main.beancount

identify:
    python3 main.py identify ~/Downloads/

alias fmt := format
format:
    bean-format -o main.beancount main.beancount

alias cp := copy
copy:
    cp $(python3 main.py identify ~/Downloads/ | grep -oP '^\* \K/home/\S+(?= \.\.\. OK)') ./documents

alias mv := move
move:
    mv $(python3 main.py identify ~/Downloads/ | grep -oP '^\* \K/home/\S+(?= \.\.\. OK)') ./documents

test:
    python3 main.py identify ~/Downloads/ | grep -oP '^\* \K/home/\S+(?= \.\.\. OK)'

extract:
    python3 main.py extract ~/Downloads/ -e main.beancount > tmp.beancount

append:
    head -n -1 tmp.beancount  >> main.beancount
