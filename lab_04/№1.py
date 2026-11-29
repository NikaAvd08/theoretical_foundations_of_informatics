tree = {
    "Завод": ["Основное производство", "Логистика", "Техническая служба"],
    "Основное производство": ["Литейный цех", "Сборочный цех"],
    "Логистика": ["Склад готовой продукции", "Транспортный отдел"],
    "Сборочный цех": ["Участок монтажа"],
    "Техническая служба": [],
    "Литейный цех": [],
    "Склад готовой продукции": [],
    "Транспортный отдел": [],
    "Участок монтажа": []
}

def get_leaves(tree, node):
    if len(tree[node]) == 0: return [node]
    res = []
    for n in tree[node]:
        res.extend(get_leaves(tree, n))
    return res

def tree_height(tree,node):
    if len(tree[node])==0: return 0
    return max([tree_height(tree,n) + 1 for n in tree[node]])

def find_path(tree,node,target):
    if node == target: return [node]
    for n in tree[node]:
        fp = find_path(tree,n,target)
        if fp is not None:
            return [node] + fp

def main():
    print(get_leaves(tree,"Завод"), '\n')
    print(tree_height(tree,"Завод"), '\n')
    print(find_path(tree,"Завод", "Участок монтажа"),'\n')
    print(find_path(tree,"Основное производство", "Логистика"))

if __name__ == '__main__':
    main()