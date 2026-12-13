# `from __future__ import annotations` 是干什么的

文件开头常有这一行：

```python
from __future__ import annotations
```

它不参加任何计算。函数该返回什么，还是由函数体决定。它只改一件事：这个文件里的类型标注，在定义函数、类的那一刻，要不要立刻去认那些名字。

下面的例子都在 Python 3.12 上跑过。文末会单独说 Python 3.14 起的变化，因为那一版的默认行为和 3.12 不一样，而这行导入的行为没有变。

## 先把标注和计算分开

```python
def normalize(x: list[float]) -> list[float]:
    if not x:
        return []
    mean = sum(x) / len(x)
    return [v - mean for v in x]
```

冒号下面三行才是在干活：空列表直接返回，否则先算平均值，再让每个数减去平均值。`normalize([1.0, 2.0, 3.0])` 得到 `[-1.0, 0.0, 1.0]`。

`x: list[float]` 和 `-> list[float]` 是类型标注，读作「参数是一组小数，返回值也是一组小数」。Python 执行这个函数时不靠它们算结果。删掉文件开头的那行导入，这个返回值不变。

## 定义的那一刻，标注会被存起来

Python 执行到 `def` 时，会把标注放进函数的 `__annotations__`。从 Python 3.0 到 3.13，默认是当场求值：名字存在，就存真正的类型对象；名字不存在，就在这一刻报错。

没有那行导入时：

```python
def f(x: int) -> int:
    return x

print(f.__annotations__)
```

输出：

```text
{'x': <class 'int'>, 'return': <class 'int'>}
```

同一个函数，文件开头加上 `from __future__ import annotations` 之后：

```text
{'x': 'int', 'return': 'int'}
```

标注被原样记成字符串。定义函数时，Python 先不去找 `int` 这个名字。这是 [PEP 563](https://peps.python.org/pep-0563/) 规定的行为，从 Python 3.7 就可以用。

## 名字还不存在时，默认行为会报错

一个类在写完之前，标注里就要提到它自己：

```python
class Node:
    def __init__(self, child: Node | None):
        self.child = child
```

Python 执行到 `def __init__` 时，类体还没跑完，名字 `Node` 还不存在。在 Python 3.12 上，这段代码会报：

```text
NameError: name 'Node' is not defined
```

加上 `from __future__ import annotations` 之后，`Node | None` 先被记成字符串 `'Node | None'`，定义阶段不再去找 `Node`，类可以正常创建：

```python
from __future__ import annotations

class Node:
    def __init__(self, child: Node | None):
        self.child = child

print(Node.__init__.__annotations__)
# {'child': 'Node | None'}
```

同一件事还有一种写法：给标注手动加上引号，也不用这行导入。

```python
class Node:
    def __init__(self, child: "Node | None"):
        self.child = child
```

这行导入等于让本文件里的标注全部自动加上这种「先当文字记下」的待遇，省得每个还没定义的名字都自己写引号。

## 这行不是每个文件都要写

标注里用到的名字，在写到那一行时已经存在，就不必加它。`int`、`str`、`None` 一直都在。`list[float]`、`dict[str, int]` 这种写法从 Python 3.9 起也可以直接写，定义时认得到。

下面这个文件在 Python 3.12 上不加那行导入也能运行：

```python
def squared_evens(n: int) -> list[int]:
    return [x * x for x in range(n) if x % 2 == 0]
```

需要它的场合，是标注里出现了此时还不存在的名字。常见的是类提到自己，或者两个类互相引用，后定义的那个名字先被写进了标注。

库代码里仍经常留着它，多半是因为同一份源码要在 3.7 到 3.13 上都能导入，作者不想给每个前向引用加引号。它出现在文件顶部，不代表这份代码的逻辑依赖它。

## Python 3.14 把默认行为换了

Python 3.14 起，标注默认不再在定义时立刻求值，而是推迟到有人读取标注时再算。这是 [PEP 649](https://peps.python.org/pep-0649/) 和 [PEP 749](https://peps.python.org/pep-0749/)，和 PEP 563 的「全部变成字符串」不是一回事。官方说明见 [What's new in Python 3.14](https://docs.python.org/3/whatsnew/3.14.html) 和 [`annotationlib`](https://docs.python.org/3/library/annotationlib.html)。

三套行为可以这样区分：

| | 定义函数时 | 存下来的是什么 |
|---|---|---|
| Python 3.0–3.13 的默认 | 立刻求值 | 类型对象。名字不存在就报 `NameError` |
| 写了 `from __future__ import annotations` | 不求值 | 字符串。3.7 到 3.14 都是这样 |
| Python 3.14 起的默认 | 先记下，用到再求值 | 读取时得到类型对象。名字可以晚一点才存在 |

因此在 3.14 上，前面的 `Node` 不必再加这行导入，也不必给 `Node` 加引号。读取标注时类已经定义完，求值可以成功。

如果文件里仍然写了 `from __future__ import annotations`，3.14 不会改用新的默认行为，标注还是字符串。这个 future 导入当初曾计划在 3.10 变成强制行为，后来取消了。按 PEP 749，它会继续保留到 Python 3.13 结束维护之后，再进入弃用，不会在 3.14 里突然失效。

## 写的时候怎么选

目标版本是 Python 3.12 或更早：标注只使用已经存在的类型时，这行可以不写。标注要提到尚未定义的类时，在文件开头加这一行，或者把那个标注写成带引号的字符串。

目标版本已经是 Python 3.14 或更新：前向引用交给默认的推迟求值即可。只为了前向引用而留着 `from __future__ import annotations`，会让标注一直是字符串，运行时要检查类型的库（例如要读取真实类型对象的代码）还得再把字符串解析回去。
