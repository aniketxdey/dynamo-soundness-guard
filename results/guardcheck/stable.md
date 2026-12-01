# guardcheck report

- `torch`: `2.15.0`
- `torch_git`: `d0f2af8b66b20da4baa50644c0cd3f887a2eae2e`
- `python`: `3.13.15`
- `platform`: `Darwin arm64`
- `guards_method_descriptors`: `False`
- `guards_getset_member_descriptors`: `False`
- `guards_wrapper_descriptors`: `False`

574 runs over 82 cases.

| verdict | runs |
|---|---|
| ERROR | 7 |
| GRAPH_BREAK | 98 |
| RECOMPILED | 98 |
| RUNTIME | 35 |
| STALE | 336 |

Legend: STALE = wrong result (missing guard), ok = recompiled on a guard failure, rt = one entry serves both values at run time, gb = graph break, vac = vacuous pair, err = error.

| case | closure | arg | mutated_cell | global | default_arg | attr | container |
|---|---|---|---|---|---|---|---|
| `method_descriptor.call.Tensor` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `method_descriptor.call.Tensor.dunder` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `method_descriptor.call.Tensor.unary` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `method_descriptor.call.Tensor.int` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `method_descriptor.call.str` | gb | gb | gb | gb | gb | gb | gb |
| `method_descriptor.call.list` | gb | gb | gb | gb | gb | gb | gb |
| `method_descriptor.name.Tensor` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `method_descriptor.is.Tensor` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `method_descriptor.eq.Tensor` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `method_descriptor.hash.Tensor` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `method_descriptor.dict_key.Tensor` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `method_descriptor.repr.Tensor` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `wrapper_descriptor.call` | gb | gb | gb | gb | gb | gb | gb |
| `wrapper_descriptor.call.float` | gb | gb | gb | gb | gb | gb | gb |
| `wrapper_descriptor.name` | rt | rt | rt | rt | rt | rt | rt |
| `wrapper_descriptor.is` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `wrapper_descriptor.eq` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `wrapper_descriptor.hash` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `wrapper_descriptor.dict_key` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `wrapper_descriptor.repr` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `classmethod_descriptor.name` | rt | rt | rt | rt | rt | rt | rt |
| `classmethod_descriptor.is` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `classmethod_descriptor.eq` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `classmethod_descriptor.hash` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `classmethod_descriptor.dict_key` | ok | ok | ok | ok | ok | ok | ok |
| `classmethod_descriptor.repr` | gb | gb | gb | gb | gb | gb | gb |
| `method-wrapper.call.getset` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `method-wrapper.call.member` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `method-wrapper.call.bound` | gb | gb | gb | gb | gb | gb | gb |
| `method-wrapper.name` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `getset_descriptor.get.Tensor` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `getset_descriptor.get.Tensor.tensor` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `getset_descriptor.get_owner.Tensor` | rt | rt | rt | rt | rt | rt | rt |
| `getset_descriptor.getattr_by_name` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `getset_descriptor.qualname` | rt | rt | rt | rt | rt | rt | rt |
| `getset_descriptor.objclass` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `getset_descriptor.doc` | rt | rt | rt | rt | rt | rt | rt |
| `getset_descriptor.id` | ok | ok | ok | ok | ok | ok | ok |
| `getset_descriptor.name.Tensor` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `getset_descriptor.is.Tensor` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `getset_descriptor.eq.Tensor` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `getset_descriptor.hash.Tensor` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `getset_descriptor.dict_key.Tensor` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `getset_descriptor.repr.Tensor` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `getset_descriptor.get.function` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `getset_descriptor.name.function` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `getset_descriptor.get.dtype` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `member_descriptor.get.slots` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `member_descriptor.getattr_by_name.config` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `member_descriptor.get.config` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `member_descriptor.set.slots` | err | err | err | err | err | err | err |
| `member_descriptor.get.C-struct` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `member_descriptor.name.slots` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `member_descriptor.is.slots` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `member_descriptor.eq.slots` | gb | gb | gb | gb | gb | gb | gb |
| `member_descriptor.hash.slots` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `member_descriptor.dict_key.slots` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `member_descriptor.repr.slots` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `property.get` | ok | ok | ok | ok | ok | ok | ok |
| `property.fget_name` | ok | ok | ok | ok | ok | ok | ok |
| `property.is` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `staticmethod.func_call` | ok | ok | ok | ok | ok | ok | ok |
| `staticmethod.get_call` | gb | gb | gb | gb | gb | gb | gb |
| `classmethod.get_call` | gb | gb | gb | gb | gb | gb | gb |
| `tuplegetter.get` | gb | gb | gb | gb | gb | gb | gb |
| `tuplegetter.is` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `user_object.is` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `user_object.attr` | ok | ok | ok | ok | ok | ok | ok |
| `builtin_function.call.torch` | ok | ok | ok | ok | ok | ok | ok |
| `builtin_function.call.operator` | ok | ok | ok | ok | ok | ok | ok |
| `builtin_function.call.math` | ok | ok | ok | ok | ok | ok | ok |
| `builtin_function.call.builtins` | ok | ok | ok | ok | ok | ok | ok |
| `python_function.call` | ok | ok | ok | ok | ok | ok | ok |
| `python_function.name` | ok | ok | ok | ok | ok | ok | ok |
| `bound_method.call.Tensor` | gb | gb | gb | gb | gb | gb | gb |
| `bound_method.call.MethodType` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `partial.call.torch` | ok | ok | ok | ok | ok | ok | ok |
| `partial.call.descriptor` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `operator_object.call.attrgetter` | gb | gb | gb | gb | gb | gb | gb |
| `operator_object.call.itemgetter` | gb | gb | gb | gb | gb | gb | gb |
| `operator_object.call.methodcaller` | gb | gb | gb | gb | gb | gb | gb |
| `nested_closure.call` | ok | ok | ok | ok | ok | ok | ok |

## Stale results

- `method_descriptor.call.Tensor` via `closure`: expected `T(2, 3)torch.float32[2.0, -4.0, 6.0, 12.0, 15.0, -18.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 7.0, 8.0, -3.0]`; guards on the value: none
- `method_descriptor.call.Tensor` via `arg`: expected `T(2, 3)torch.float32[2.0, -4.0, 6.0, 12.0, 15.0, -18.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 7.0, 8.0, -3.0]`; guards on the value: none
- `method_descriptor.call.Tensor` via `mutated_cell`: expected `T(2, 3)torch.float32[2.0, -4.0, 6.0, 12.0, 15.0, -18.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 7.0, 8.0, -3.0]`; guards on the value: none
- `method_descriptor.call.Tensor` via `global`: expected `T(2, 3)torch.float32[2.0, -4.0, 6.0, 12.0, 15.0, -18.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 7.0, 8.0, -3.0]`; guards on the value: none
- `method_descriptor.call.Tensor` via `default_arg`: expected `T(2, 3)torch.float32[2.0, -4.0, 6.0, 12.0, 15.0, -18.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 7.0, 8.0, -3.0]`; guards on the value: none
- `method_descriptor.call.Tensor` via `attr`: expected `T(2, 3)torch.float32[2.0, -4.0, 6.0, 12.0, 15.0, -18.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 7.0, 8.0, -3.0]`; guards on the value: none
- `method_descriptor.call.Tensor` via `container`: expected `T(2, 3)torch.float32[2.0, -4.0, 6.0, 12.0, 15.0, -18.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 7.0, 8.0, -3.0]`; guards on the value: none
- `method_descriptor.call.Tensor.dunder` via `closure`: expected `T(2, 3)torch.float32[2.0, -4.0, 6.0, 12.0, 15.0, -18.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 7.0, 8.0, -3.0]`; guards on the value: none (pytorch/pytorch#197811)
- `method_descriptor.call.Tensor.dunder` via `arg`: expected `T(2, 3)torch.float32[2.0, -4.0, 6.0, 12.0, 15.0, -18.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 7.0, 8.0, -3.0]`; guards on the value: none (pytorch/pytorch#197811)
- `method_descriptor.call.Tensor.dunder` via `mutated_cell`: expected `T(2, 3)torch.float32[2.0, -4.0, 6.0, 12.0, 15.0, -18.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 7.0, 8.0, -3.0]`; guards on the value: none (pytorch/pytorch#197811)
- `method_descriptor.call.Tensor.dunder` via `global`: expected `T(2, 3)torch.float32[2.0, -4.0, 6.0, 12.0, 15.0, -18.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 7.0, 8.0, -3.0]`; guards on the value: none (pytorch/pytorch#197811)
- `method_descriptor.call.Tensor.dunder` via `default_arg`: expected `T(2, 3)torch.float32[2.0, -4.0, 6.0, 12.0, 15.0, -18.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 7.0, 8.0, -3.0]`; guards on the value: none (pytorch/pytorch#197811)
- `method_descriptor.call.Tensor.dunder` via `attr`: expected `T(2, 3)torch.float32[2.0, -4.0, 6.0, 12.0, 15.0, -18.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 7.0, 8.0, -3.0]`; guards on the value: none (pytorch/pytorch#197811)
- `method_descriptor.call.Tensor.dunder` via `container`: expected `T(2, 3)torch.float32[2.0, -4.0, 6.0, 12.0, 15.0, -18.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 7.0, 8.0, -3.0]`; guards on the value: none (pytorch/pytorch#197811)
- `method_descriptor.call.Tensor.unary` via `closure`: expected `T(2, 3)torch.float32[0.7615941762924194, -0.9640275835990906, 0.9950547814369202, 0.9993293285369873, 0.9999092221260071, -0.9999877214431763]`, got `T(2, 3)torch.float32[1.0, 0.0, 3.0, 4.0, 5.0, 0.0]`; guards on the value: none
- `method_descriptor.call.Tensor.unary` via `arg`: expected `T(2, 3)torch.float32[0.7615941762924194, -0.9640275835990906, 0.9950547814369202, 0.9993293285369873, 0.9999092221260071, -0.9999877214431763]`, got `T(2, 3)torch.float32[1.0, 0.0, 3.0, 4.0, 5.0, 0.0]`; guards on the value: none
- `method_descriptor.call.Tensor.unary` via `mutated_cell`: expected `T(2, 3)torch.float32[0.7615941762924194, -0.9640275835990906, 0.9950547814369202, 0.9993293285369873, 0.9999092221260071, -0.9999877214431763]`, got `T(2, 3)torch.float32[1.0, 0.0, 3.0, 4.0, 5.0, 0.0]`; guards on the value: none
- `method_descriptor.call.Tensor.unary` via `global`: expected `T(2, 3)torch.float32[0.7615941762924194, -0.9640275835990906, 0.9950547814369202, 0.9993293285369873, 0.9999092221260071, -0.9999877214431763]`, got `T(2, 3)torch.float32[1.0, 0.0, 3.0, 4.0, 5.0, 0.0]`; guards on the value: none
- `method_descriptor.call.Tensor.unary` via `default_arg`: expected `T(2, 3)torch.float32[0.7615941762924194, -0.9640275835990906, 0.9950547814369202, 0.9993293285369873, 0.9999092221260071, -0.9999877214431763]`, got `T(2, 3)torch.float32[1.0, 0.0, 3.0, 4.0, 5.0, 0.0]`; guards on the value: none
- `method_descriptor.call.Tensor.unary` via `attr`: expected `T(2, 3)torch.float32[0.7615941762924194, -0.9640275835990906, 0.9950547814369202, 0.9993293285369873, 0.9999092221260071, -0.9999877214431763]`, got `T(2, 3)torch.float32[1.0, 0.0, 3.0, 4.0, 5.0, 0.0]`; guards on the value: none
- `method_descriptor.call.Tensor.unary` via `container`: expected `T(2, 3)torch.float32[0.7615941762924194, -0.9640275835990906, 0.9950547814369202, 0.9993293285369873, 0.9999092221260071, -0.9999877214431763]`, got `T(2, 3)torch.float32[1.0, 0.0, 3.0, 4.0, 5.0, 0.0]`; guards on the value: none
- `method_descriptor.call.Tensor.int` via `closure`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 2)`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 6)`; guards on the value: none
- `method_descriptor.call.Tensor.int` via `arg`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 2)`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 6)`; guards on the value: none
- `method_descriptor.call.Tensor.int` via `mutated_cell`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 2)`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 6)`; guards on the value: none
- `method_descriptor.call.Tensor.int` via `global`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 2)`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 6)`; guards on the value: none
- `method_descriptor.call.Tensor.int` via `default_arg`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 2)`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 6)`; guards on the value: none
- `method_descriptor.call.Tensor.int` via `attr`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 2)`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 6)`; guards on the value: none
- `method_descriptor.call.Tensor.int` via `container`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 2)`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 6)`; guards on the value: none
- `method_descriptor.name.Tensor` via `closure`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'mul')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'add')`; guards on the value: none
- `method_descriptor.name.Tensor` via `arg`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'mul')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'add')`; guards on the value: none
- `method_descriptor.name.Tensor` via `mutated_cell`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'mul')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'add')`; guards on the value: none
- `method_descriptor.name.Tensor` via `global`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'mul')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'add')`; guards on the value: none
- `method_descriptor.name.Tensor` via `default_arg`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'mul')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'add')`; guards on the value: none
- `method_descriptor.name.Tensor` via `attr`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'mul')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'add')`; guards on the value: none
- `method_descriptor.name.Tensor` via `container`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'mul')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'add')`; guards on the value: none
- `method_descriptor.is.Tensor` via `closure`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `method_descriptor.is.Tensor` via `arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `method_descriptor.is.Tensor` via `mutated_cell`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `method_descriptor.is.Tensor` via `global`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `method_descriptor.is.Tensor` via `default_arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `method_descriptor.is.Tensor` via `attr`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `method_descriptor.is.Tensor` via `container`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `method_descriptor.eq.Tensor` via `closure`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `method_descriptor.eq.Tensor` via `arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `method_descriptor.eq.Tensor` via `mutated_cell`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `method_descriptor.eq.Tensor` via `global`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `method_descriptor.eq.Tensor` via `default_arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `method_descriptor.eq.Tensor` via `attr`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `method_descriptor.eq.Tensor` via `container`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `method_descriptor.hash.Tensor` via `closure`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `method_descriptor.hash.Tensor` via `arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `method_descriptor.hash.Tensor` via `mutated_cell`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `method_descriptor.hash.Tensor` via `global`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `method_descriptor.hash.Tensor` via `default_arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `method_descriptor.hash.Tensor` via `attr`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `method_descriptor.hash.Tensor` via `container`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `method_descriptor.dict_key.Tensor` via `closure`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `method_descriptor.dict_key.Tensor` via `arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `method_descriptor.dict_key.Tensor` via `mutated_cell`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `method_descriptor.dict_key.Tensor` via `global`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `method_descriptor.dict_key.Tensor` via `default_arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `method_descriptor.dict_key.Tensor` via `attr`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `method_descriptor.dict_key.Tensor` via `container`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `method_descriptor.repr.Tensor` via `closure`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<method 'mul' of 'torch._C.TensorBase' objects>")`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<method 'add' of 'torch._C.TensorBase' objects>")`; guards on the value: none
- `method_descriptor.repr.Tensor` via `arg`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<method 'mul' of 'torch._C.TensorBase' objects>")`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<method 'add' of 'torch._C.TensorBase' objects>")`; guards on the value: none
- `method_descriptor.repr.Tensor` via `mutated_cell`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<method 'mul' of 'torch._C.TensorBase' objects>")`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<method 'add' of 'torch._C.TensorBase' objects>")`; guards on the value: none
- `method_descriptor.repr.Tensor` via `global`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<method 'mul' of 'torch._C.TensorBase' objects>")`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<method 'add' of 'torch._C.TensorBase' objects>")`; guards on the value: none
- `method_descriptor.repr.Tensor` via `default_arg`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<method 'mul' of 'torch._C.TensorBase' objects>")`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<method 'add' of 'torch._C.TensorBase' objects>")`; guards on the value: none
- `method_descriptor.repr.Tensor` via `attr`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<method 'mul' of 'torch._C.TensorBase' objects>")`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<method 'add' of 'torch._C.TensorBase' objects>")`; guards on the value: none
- `method_descriptor.repr.Tensor` via `container`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<method 'mul' of 'torch._C.TensorBase' objects>")`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<method 'add' of 'torch._C.TensorBase' objects>")`; guards on the value: none
- `wrapper_descriptor.is` via `closure`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `wrapper_descriptor.is` via `arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `wrapper_descriptor.is` via `mutated_cell`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `wrapper_descriptor.is` via `global`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `wrapper_descriptor.is` via `default_arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `wrapper_descriptor.is` via `attr`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `wrapper_descriptor.is` via `container`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `wrapper_descriptor.eq` via `closure`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `wrapper_descriptor.eq` via `arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `wrapper_descriptor.eq` via `mutated_cell`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `wrapper_descriptor.eq` via `global`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `wrapper_descriptor.eq` via `default_arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `wrapper_descriptor.eq` via `attr`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `wrapper_descriptor.eq` via `container`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `wrapper_descriptor.hash` via `closure`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `wrapper_descriptor.hash` via `arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `wrapper_descriptor.hash` via `mutated_cell`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `wrapper_descriptor.hash` via `global`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `wrapper_descriptor.hash` via `default_arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `wrapper_descriptor.hash` via `attr`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `wrapper_descriptor.hash` via `container`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `wrapper_descriptor.dict_key` via `closure`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `wrapper_descriptor.dict_key` via `arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `wrapper_descriptor.dict_key` via `mutated_cell`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `wrapper_descriptor.dict_key` via `global`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `wrapper_descriptor.dict_key` via `default_arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `wrapper_descriptor.dict_key` via `attr`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `wrapper_descriptor.dict_key` via `container`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `wrapper_descriptor.repr` via `closure`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<slot wrapper '__mul__' of 'int' objects>")`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<slot wrapper '__add__' of 'int' objects>")`; guards on the value: none
- `wrapper_descriptor.repr` via `arg`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<slot wrapper '__mul__' of 'int' objects>")`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<slot wrapper '__add__' of 'int' objects>")`; guards on the value: none
- `wrapper_descriptor.repr` via `mutated_cell`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<slot wrapper '__mul__' of 'int' objects>")`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<slot wrapper '__add__' of 'int' objects>")`; guards on the value: none
- `wrapper_descriptor.repr` via `global`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<slot wrapper '__mul__' of 'int' objects>")`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<slot wrapper '__add__' of 'int' objects>")`; guards on the value: none
- `wrapper_descriptor.repr` via `default_arg`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<slot wrapper '__mul__' of 'int' objects>")`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<slot wrapper '__add__' of 'int' objects>")`; guards on the value: none
- `wrapper_descriptor.repr` via `attr`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<slot wrapper '__mul__' of 'int' objects>")`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<slot wrapper '__add__' of 'int' objects>")`; guards on the value: none
- `wrapper_descriptor.repr` via `container`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<slot wrapper '__mul__' of 'int' objects>")`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<slot wrapper '__add__' of 'int' objects>")`; guards on the value: none
- `classmethod_descriptor.is` via `closure`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`; guards on the value: TYPE_MATCH(L['op'])
- `classmethod_descriptor.is` via `arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`; guards on the value: TYPE_MATCH(L['op'])
- `classmethod_descriptor.is` via `mutated_cell`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`; guards on the value: TYPE_MATCH(L['op'])
- `classmethod_descriptor.is` via `global`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`; guards on the value: TYPE_MATCH(G['OP'])
- `classmethod_descriptor.is` via `default_arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`; guards on the value: TYPE_MATCH(L['op'])
- `classmethod_descriptor.is` via `attr`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`; guards on the value: TYPE_MATCH(L['ns'].op)
- `classmethod_descriptor.is` via `container`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`; guards on the value: TYPE_MATCH(L['box'][0])
- `classmethod_descriptor.eq` via `closure`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`; guards on the value: TYPE_MATCH(L['op'])
- `classmethod_descriptor.eq` via `arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`; guards on the value: TYPE_MATCH(L['op'])
- `classmethod_descriptor.eq` via `mutated_cell`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`; guards on the value: TYPE_MATCH(L['op'])
- `classmethod_descriptor.eq` via `global`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`; guards on the value: TYPE_MATCH(G['OP'])
- `classmethod_descriptor.eq` via `default_arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`; guards on the value: TYPE_MATCH(L['op'])
- `classmethod_descriptor.eq` via `attr`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`; guards on the value: TYPE_MATCH(L['ns'].op)
- `classmethod_descriptor.eq` via `container`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`; guards on the value: TYPE_MATCH(L['box'][0])
- `classmethod_descriptor.hash` via `closure`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`; guards on the value: TYPE_MATCH(L['op'])
- `classmethod_descriptor.hash` via `arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`; guards on the value: TYPE_MATCH(L['op'])
- `classmethod_descriptor.hash` via `mutated_cell`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`; guards on the value: TYPE_MATCH(L['op'])
- `classmethod_descriptor.hash` via `global`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`; guards on the value: TYPE_MATCH(G['OP'])
- `classmethod_descriptor.hash` via `default_arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`; guards on the value: TYPE_MATCH(L['op'])
- `classmethod_descriptor.hash` via `attr`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`; guards on the value: TYPE_MATCH(L['ns'].op)
- `classmethod_descriptor.hash` via `container`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`; guards on the value: TYPE_MATCH(L['box'][0])
- `method-wrapper.call.getset` via `closure`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 2)`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], (2, 3))`; guards on the value: none
- `method-wrapper.call.getset` via `arg`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 2)`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], (2, 3))`; guards on the value: none
- `method-wrapper.call.getset` via `mutated_cell`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 2)`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], (2, 3))`; guards on the value: none
- `method-wrapper.call.getset` via `global`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 2)`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], (2, 3))`; guards on the value: none
- `method-wrapper.call.getset` via `default_arg`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 2)`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], (2, 3))`; guards on the value: none
- `method-wrapper.call.getset` via `attr`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 2)`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], (2, 3))`; guards on the value: none
- `method-wrapper.call.getset` via `container`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 2)`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], (2, 3))`; guards on the value: none
- `method-wrapper.call.member` via `closure`: expected `T(2, 3)torch.float32[8.0, 5.0, 10.0, 11.0, 12.0, 1.0]`, got `T(2, 3)torch.float32[4.0, 1.0, 6.0, 7.0, 8.0, -3.0]`; guards on the value: none
- `method-wrapper.call.member` via `arg`: expected `T(2, 3)torch.float32[8.0, 5.0, 10.0, 11.0, 12.0, 1.0]`, got `T(2, 3)torch.float32[4.0, 1.0, 6.0, 7.0, 8.0, -3.0]`; guards on the value: none
- `method-wrapper.call.member` via `mutated_cell`: expected `T(2, 3)torch.float32[8.0, 5.0, 10.0, 11.0, 12.0, 1.0]`, got `T(2, 3)torch.float32[4.0, 1.0, 6.0, 7.0, 8.0, -3.0]`; guards on the value: none
- `method-wrapper.call.member` via `global`: expected `T(2, 3)torch.float32[8.0, 5.0, 10.0, 11.0, 12.0, 1.0]`, got `T(2, 3)torch.float32[4.0, 1.0, 6.0, 7.0, 8.0, -3.0]`; guards on the value: none
- `method-wrapper.call.member` via `default_arg`: expected `T(2, 3)torch.float32[8.0, 5.0, 10.0, 11.0, 12.0, 1.0]`, got `T(2, 3)torch.float32[4.0, 1.0, 6.0, 7.0, 8.0, -3.0]`; guards on the value: none
- `method-wrapper.call.member` via `attr`: expected `T(2, 3)torch.float32[8.0, 5.0, 10.0, 11.0, 12.0, 1.0]`, got `T(2, 3)torch.float32[4.0, 1.0, 6.0, 7.0, 8.0, -3.0]`; guards on the value: none
- `method-wrapper.call.member` via `container`: expected `T(2, 3)torch.float32[8.0, 5.0, 10.0, 11.0, 12.0, 1.0]`, got `T(2, 3)torch.float32[4.0, 1.0, 6.0, 7.0, 8.0, -3.0]`; guards on the value: none
- `method-wrapper.name` via `closure`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__set__')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__get__')`; guards on the value: none
- `method-wrapper.name` via `arg`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__set__')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__get__')`; guards on the value: none
- `method-wrapper.name` via `mutated_cell`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__set__')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__get__')`; guards on the value: none
- `method-wrapper.name` via `global`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__set__')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__get__')`; guards on the value: none
- `method-wrapper.name` via `default_arg`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__set__')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__get__')`; guards on the value: none
- `method-wrapper.name` via `attr`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__set__')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__get__')`; guards on the value: none
- `method-wrapper.name` via `container`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__set__')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__get__')`; guards on the value: none
- `getset_descriptor.get.Tensor` via `closure`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 2)`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], (2, 3))`; guards on the value: none
- `getset_descriptor.get.Tensor` via `arg`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 2)`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], (2, 3))`; guards on the value: none
- `getset_descriptor.get.Tensor` via `mutated_cell`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 2)`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], (2, 3))`; guards on the value: none
- `getset_descriptor.get.Tensor` via `global`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 2)`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], (2, 3))`; guards on the value: none
- `getset_descriptor.get.Tensor` via `default_arg`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 2)`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], (2, 3))`; guards on the value: none
- `getset_descriptor.get.Tensor` via `attr`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 2)`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], (2, 3))`; guards on the value: none
- `getset_descriptor.get.Tensor` via `container`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 2)`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], (2, 3))`; guards on the value: none
- `getset_descriptor.get.Tensor.tensor` via `closure`: expected `T(3, 2)torch.float32[2.0, 5.0, -1.0, 6.0, 4.0, -5.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.get.Tensor.tensor` via `arg`: expected `T(3, 2)torch.float32[2.0, 5.0, -1.0, 6.0, 4.0, -5.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.get.Tensor.tensor` via `mutated_cell`: expected `T(3, 2)torch.float32[2.0, 5.0, -1.0, 6.0, 4.0, -5.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.get.Tensor.tensor` via `global`: expected `T(3, 2)torch.float32[2.0, 5.0, -1.0, 6.0, 4.0, -5.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.get.Tensor.tensor` via `default_arg`: expected `T(3, 2)torch.float32[2.0, 5.0, -1.0, 6.0, 4.0, -5.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.get.Tensor.tensor` via `attr`: expected `T(3, 2)torch.float32[2.0, 5.0, -1.0, 6.0, 4.0, -5.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.get.Tensor.tensor` via `container`: expected `T(3, 2)torch.float32[2.0, 5.0, -1.0, 6.0, 4.0, -5.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.getattr_by_name` via `closure`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 2)`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], (2, 3))`; guards on the value: none
- `getset_descriptor.getattr_by_name` via `arg`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 2)`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], (2, 3))`; guards on the value: none
- `getset_descriptor.getattr_by_name` via `mutated_cell`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 2)`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], (2, 3))`; guards on the value: none
- `getset_descriptor.getattr_by_name` via `global`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 2)`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], (2, 3))`; guards on the value: none
- `getset_descriptor.getattr_by_name` via `default_arg`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 2)`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], (2, 3))`; guards on the value: none
- `getset_descriptor.getattr_by_name` via `attr`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 2)`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], (2, 3))`; guards on the value: none
- `getset_descriptor.getattr_by_name` via `container`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 2)`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], (2, 3))`; guards on the value: none
- `getset_descriptor.objclass` via `closure`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.objclass` via `arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.objclass` via `mutated_cell`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.objclass` via `global`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.objclass` via `default_arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.objclass` via `attr`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.objclass` via `container`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.name.Tensor` via `closure`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'ndim')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'shape')`; guards on the value: none
- `getset_descriptor.name.Tensor` via `arg`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'ndim')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'shape')`; guards on the value: none
- `getset_descriptor.name.Tensor` via `mutated_cell`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'ndim')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'shape')`; guards on the value: none
- `getset_descriptor.name.Tensor` via `global`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'ndim')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'shape')`; guards on the value: none
- `getset_descriptor.name.Tensor` via `default_arg`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'ndim')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'shape')`; guards on the value: none
- `getset_descriptor.name.Tensor` via `attr`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'ndim')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'shape')`; guards on the value: none
- `getset_descriptor.name.Tensor` via `container`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'ndim')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'shape')`; guards on the value: none
- `getset_descriptor.is.Tensor` via `closure`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.is.Tensor` via `arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.is.Tensor` via `mutated_cell`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.is.Tensor` via `global`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.is.Tensor` via `default_arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.is.Tensor` via `attr`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.is.Tensor` via `container`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.eq.Tensor` via `closure`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.eq.Tensor` via `arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.eq.Tensor` via `mutated_cell`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.eq.Tensor` via `global`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.eq.Tensor` via `default_arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.eq.Tensor` via `attr`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.eq.Tensor` via `container`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.hash.Tensor` via `closure`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.hash.Tensor` via `arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.hash.Tensor` via `mutated_cell`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.hash.Tensor` via `global`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.hash.Tensor` via `default_arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.hash.Tensor` via `attr`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.hash.Tensor` via `container`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.dict_key.Tensor` via `closure`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.dict_key.Tensor` via `arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.dict_key.Tensor` via `mutated_cell`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.dict_key.Tensor` via `global`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.dict_key.Tensor` via `default_arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.dict_key.Tensor` via `attr`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.dict_key.Tensor` via `container`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.repr.Tensor` via `closure`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<attribute 'ndim' of 'torch._C.TensorBase' objects>")`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<attribute 'shape' of 'torch._C.TensorBase' objects>")`; guards on the value: none
- `getset_descriptor.repr.Tensor` via `arg`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<attribute 'ndim' of 'torch._C.TensorBase' objects>")`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<attribute 'shape' of 'torch._C.TensorBase' objects>")`; guards on the value: none
- `getset_descriptor.repr.Tensor` via `mutated_cell`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<attribute 'ndim' of 'torch._C.TensorBase' objects>")`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<attribute 'shape' of 'torch._C.TensorBase' objects>")`; guards on the value: none
- `getset_descriptor.repr.Tensor` via `global`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<attribute 'ndim' of 'torch._C.TensorBase' objects>")`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<attribute 'shape' of 'torch._C.TensorBase' objects>")`; guards on the value: none
- `getset_descriptor.repr.Tensor` via `default_arg`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<attribute 'ndim' of 'torch._C.TensorBase' objects>")`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<attribute 'shape' of 'torch._C.TensorBase' objects>")`; guards on the value: none
- `getset_descriptor.repr.Tensor` via `attr`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<attribute 'ndim' of 'torch._C.TensorBase' objects>")`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<attribute 'shape' of 'torch._C.TensorBase' objects>")`; guards on the value: none
- `getset_descriptor.repr.Tensor` via `container`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<attribute 'ndim' of 'torch._C.TensorBase' objects>")`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<attribute 'shape' of 'torch._C.TensorBase' objects>")`; guards on the value: none
- `getset_descriptor.get.function` via `closure`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], True)`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], False)`; guards on the value: none
- `getset_descriptor.get.function` via `arg`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], True)`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], False)`; guards on the value: none
- `getset_descriptor.get.function` via `mutated_cell`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], True)`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], False)`; guards on the value: none
- `getset_descriptor.get.function` via `global`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], True)`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], False)`; guards on the value: none
- `getset_descriptor.get.function` via `default_arg`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], True)`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], False)`; guards on the value: none
- `getset_descriptor.get.function` via `attr`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], True)`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], False)`; guards on the value: none
- `getset_descriptor.get.function` via `container`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], True)`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], False)`; guards on the value: none
- `getset_descriptor.name.function` via `closure`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__defaults__')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__code__')`; guards on the value: none
- `getset_descriptor.name.function` via `arg`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__defaults__')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__code__')`; guards on the value: none
- `getset_descriptor.name.function` via `mutated_cell`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__defaults__')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__code__')`; guards on the value: none
- `getset_descriptor.name.function` via `global`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__defaults__')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__code__')`; guards on the value: none
- `getset_descriptor.name.function` via `default_arg`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__defaults__')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__code__')`; guards on the value: none
- `getset_descriptor.name.function` via `attr`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__defaults__')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__code__')`; guards on the value: none
- `getset_descriptor.name.function` via `container`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__defaults__')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__code__')`; guards on the value: none
- `getset_descriptor.get.dtype` via `closure`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.get.dtype` via `arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.get.dtype` via `mutated_cell`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.get.dtype` via `global`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.get.dtype` via `default_arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.get.dtype` via `attr`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `getset_descriptor.get.dtype` via `container`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `member_descriptor.get.slots` via `closure`: expected `T(2, 3)torch.float32[8.0, 5.0, 10.0, 11.0, 12.0, 1.0]`, got `T(2, 3)torch.float32[4.0, 1.0, 6.0, 7.0, 8.0, -3.0]`; guards on the value: none
- `member_descriptor.get.slots` via `arg`: expected `T(2, 3)torch.float32[8.0, 5.0, 10.0, 11.0, 12.0, 1.0]`, got `T(2, 3)torch.float32[4.0, 1.0, 6.0, 7.0, 8.0, -3.0]`; guards on the value: none
- `member_descriptor.get.slots` via `mutated_cell`: expected `T(2, 3)torch.float32[8.0, 5.0, 10.0, 11.0, 12.0, 1.0]`, got `T(2, 3)torch.float32[4.0, 1.0, 6.0, 7.0, 8.0, -3.0]`; guards on the value: none
- `member_descriptor.get.slots` via `global`: expected `T(2, 3)torch.float32[8.0, 5.0, 10.0, 11.0, 12.0, 1.0]`, got `T(2, 3)torch.float32[4.0, 1.0, 6.0, 7.0, 8.0, -3.0]`; guards on the value: none
- `member_descriptor.get.slots` via `default_arg`: expected `T(2, 3)torch.float32[8.0, 5.0, 10.0, 11.0, 12.0, 1.0]`, got `T(2, 3)torch.float32[4.0, 1.0, 6.0, 7.0, 8.0, -3.0]`; guards on the value: none
- `member_descriptor.get.slots` via `attr`: expected `T(2, 3)torch.float32[8.0, 5.0, 10.0, 11.0, 12.0, 1.0]`, got `T(2, 3)torch.float32[4.0, 1.0, 6.0, 7.0, 8.0, -3.0]`; guards on the value: none
- `member_descriptor.get.slots` via `container`: expected `T(2, 3)torch.float32[8.0, 5.0, 10.0, 11.0, 12.0, 1.0]`, got `T(2, 3)torch.float32[4.0, 1.0, 6.0, 7.0, 8.0, -3.0]`; guards on the value: none
- `member_descriptor.getattr_by_name.config` via `closure`: expected `T(2, 3)torch.float32[0.8999999761581421, -1.7999999523162842, 2.6999998092651367, 3.5999999046325684, 4.5, -5.399999618530273]`, got `T(2, 3)torch.float32[0.10000000149011612, -0.20000000298023224, 0.30000001192092896, 0.4000000059604645, 0.5, -0.6000000238418579]`; guards on the value: none
- `member_descriptor.getattr_by_name.config` via `arg`: expected `T(2, 3)torch.float32[0.8999999761581421, -1.7999999523162842, 2.6999998092651367, 3.5999999046325684, 4.5, -5.399999618530273]`, got `T(2, 3)torch.float32[0.10000000149011612, -0.20000000298023224, 0.30000001192092896, 0.4000000059604645, 0.5, -0.6000000238418579]`; guards on the value: none
- `member_descriptor.getattr_by_name.config` via `mutated_cell`: expected `T(2, 3)torch.float32[0.8999999761581421, -1.7999999523162842, 2.6999998092651367, 3.5999999046325684, 4.5, -5.399999618530273]`, got `T(2, 3)torch.float32[0.10000000149011612, -0.20000000298023224, 0.30000001192092896, 0.4000000059604645, 0.5, -0.6000000238418579]`; guards on the value: none
- `member_descriptor.getattr_by_name.config` via `global`: expected `T(2, 3)torch.float32[0.8999999761581421, -1.7999999523162842, 2.6999998092651367, 3.5999999046325684, 4.5, -5.399999618530273]`, got `T(2, 3)torch.float32[0.10000000149011612, -0.20000000298023224, 0.30000001192092896, 0.4000000059604645, 0.5, -0.6000000238418579]`; guards on the value: none
- `member_descriptor.getattr_by_name.config` via `default_arg`: expected `T(2, 3)torch.float32[0.8999999761581421, -1.7999999523162842, 2.6999998092651367, 3.5999999046325684, 4.5, -5.399999618530273]`, got `T(2, 3)torch.float32[0.10000000149011612, -0.20000000298023224, 0.30000001192092896, 0.4000000059604645, 0.5, -0.6000000238418579]`; guards on the value: none
- `member_descriptor.getattr_by_name.config` via `attr`: expected `T(2, 3)torch.float32[0.8999999761581421, -1.7999999523162842, 2.6999998092651367, 3.5999999046325684, 4.5, -5.399999618530273]`, got `T(2, 3)torch.float32[0.10000000149011612, -0.20000000298023224, 0.30000001192092896, 0.4000000059604645, 0.5, -0.6000000238418579]`; guards on the value: none
- `member_descriptor.getattr_by_name.config` via `container`: expected `T(2, 3)torch.float32[0.8999999761581421, -1.7999999523162842, 2.6999998092651367, 3.5999999046325684, 4.5, -5.399999618530273]`, got `T(2, 3)torch.float32[0.10000000149011612, -0.20000000298023224, 0.30000001192092896, 0.4000000059604645, 0.5, -0.6000000238418579]`; guards on the value: none
- `member_descriptor.get.config` via `closure`: expected `T(2, 3)torch.float32[0.8999999761581421, -1.7999999523162842, 2.6999998092651367, 3.5999999046325684, 4.5, -5.399999618530273]`, got `T(2, 3)torch.float32[0.10000000149011612, -0.20000000298023224, 0.30000001192092896, 0.4000000059604645, 0.5, -0.6000000238418579]`; guards on the value: none
- `member_descriptor.get.config` via `arg`: expected `T(2, 3)torch.float32[0.8999999761581421, -1.7999999523162842, 2.6999998092651367, 3.5999999046325684, 4.5, -5.399999618530273]`, got `T(2, 3)torch.float32[0.10000000149011612, -0.20000000298023224, 0.30000001192092896, 0.4000000059604645, 0.5, -0.6000000238418579]`; guards on the value: none
- `member_descriptor.get.config` via `mutated_cell`: expected `T(2, 3)torch.float32[0.8999999761581421, -1.7999999523162842, 2.6999998092651367, 3.5999999046325684, 4.5, -5.399999618530273]`, got `T(2, 3)torch.float32[0.10000000149011612, -0.20000000298023224, 0.30000001192092896, 0.4000000059604645, 0.5, -0.6000000238418579]`; guards on the value: none
- `member_descriptor.get.config` via `global`: expected `T(2, 3)torch.float32[0.8999999761581421, -1.7999999523162842, 2.6999998092651367, 3.5999999046325684, 4.5, -5.399999618530273]`, got `T(2, 3)torch.float32[0.10000000149011612, -0.20000000298023224, 0.30000001192092896, 0.4000000059604645, 0.5, -0.6000000238418579]`; guards on the value: none
- `member_descriptor.get.config` via `default_arg`: expected `T(2, 3)torch.float32[0.8999999761581421, -1.7999999523162842, 2.6999998092651367, 3.5999999046325684, 4.5, -5.399999618530273]`, got `T(2, 3)torch.float32[0.10000000149011612, -0.20000000298023224, 0.30000001192092896, 0.4000000059604645, 0.5, -0.6000000238418579]`; guards on the value: none
- `member_descriptor.get.config` via `attr`: expected `T(2, 3)torch.float32[0.8999999761581421, -1.7999999523162842, 2.6999998092651367, 3.5999999046325684, 4.5, -5.399999618530273]`, got `T(2, 3)torch.float32[0.10000000149011612, -0.20000000298023224, 0.30000001192092896, 0.4000000059604645, 0.5, -0.6000000238418579]`; guards on the value: none
- `member_descriptor.get.config` via `container`: expected `T(2, 3)torch.float32[0.8999999761581421, -1.7999999523162842, 2.6999998092651367, 3.5999999046325684, 4.5, -5.399999618530273]`, got `T(2, 3)torch.float32[0.10000000149011612, -0.20000000298023224, 0.30000001192092896, 0.4000000059604645, 0.5, -0.6000000238418579]`; guards on the value: none
- `member_descriptor.get.C-struct` via `closure`: expected `T(2, 3)torch.float32[3.0, -6.0, 9.0, 12.0, 15.0, -18.0]`, got `T(2, 3)torch.float32[1.0, -2.0, 3.0, 4.0, 5.0, -6.0]`; guards on the value: none
- `member_descriptor.get.C-struct` via `arg`: expected `T(2, 3)torch.float32[3.0, -6.0, 9.0, 12.0, 15.0, -18.0]`, got `T(2, 3)torch.float32[1.0, -2.0, 3.0, 4.0, 5.0, -6.0]`; guards on the value: none
- `member_descriptor.get.C-struct` via `mutated_cell`: expected `T(2, 3)torch.float32[3.0, -6.0, 9.0, 12.0, 15.0, -18.0]`, got `T(2, 3)torch.float32[1.0, -2.0, 3.0, 4.0, 5.0, -6.0]`; guards on the value: none
- `member_descriptor.get.C-struct` via `global`: expected `T(2, 3)torch.float32[3.0, -6.0, 9.0, 12.0, 15.0, -18.0]`, got `T(2, 3)torch.float32[1.0, -2.0, 3.0, 4.0, 5.0, -6.0]`; guards on the value: none
- `member_descriptor.get.C-struct` via `default_arg`: expected `T(2, 3)torch.float32[3.0, -6.0, 9.0, 12.0, 15.0, -18.0]`, got `T(2, 3)torch.float32[1.0, -2.0, 3.0, 4.0, 5.0, -6.0]`; guards on the value: none
- `member_descriptor.get.C-struct` via `attr`: expected `T(2, 3)torch.float32[3.0, -6.0, 9.0, 12.0, 15.0, -18.0]`, got `T(2, 3)torch.float32[1.0, -2.0, 3.0, 4.0, 5.0, -6.0]`; guards on the value: none
- `member_descriptor.get.C-struct` via `container`: expected `T(2, 3)torch.float32[3.0, -6.0, 9.0, 12.0, 15.0, -18.0]`, got `T(2, 3)torch.float32[1.0, -2.0, 3.0, 4.0, 5.0, -6.0]`; guards on the value: none
- `member_descriptor.name.slots` via `closure`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'second')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'first')`; guards on the value: none
- `member_descriptor.name.slots` via `arg`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'second')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'first')`; guards on the value: none
- `member_descriptor.name.slots` via `mutated_cell`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'second')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'first')`; guards on the value: none
- `member_descriptor.name.slots` via `global`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'second')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'first')`; guards on the value: none
- `member_descriptor.name.slots` via `default_arg`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'second')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'first')`; guards on the value: none
- `member_descriptor.name.slots` via `attr`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'second')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'first')`; guards on the value: none
- `member_descriptor.name.slots` via `container`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'second')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], 'first')`; guards on the value: none
- `member_descriptor.is.slots` via `closure`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `member_descriptor.is.slots` via `arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `member_descriptor.is.slots` via `mutated_cell`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `member_descriptor.is.slots` via `global`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `member_descriptor.is.slots` via `default_arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `member_descriptor.is.slots` via `attr`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `member_descriptor.is.slots` via `container`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `member_descriptor.hash.slots` via `closure`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `member_descriptor.hash.slots` via `arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `member_descriptor.hash.slots` via `mutated_cell`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `member_descriptor.hash.slots` via `global`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `member_descriptor.hash.slots` via `default_arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `member_descriptor.hash.slots` via `attr`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `member_descriptor.hash.slots` via `container`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `member_descriptor.dict_key.slots` via `closure`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `member_descriptor.dict_key.slots` via `arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `member_descriptor.dict_key.slots` via `mutated_cell`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `member_descriptor.dict_key.slots` via `global`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `member_descriptor.dict_key.slots` via `default_arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `member_descriptor.dict_key.slots` via `attr`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `member_descriptor.dict_key.slots` via `container`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `member_descriptor.repr.slots` via `closure`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<member 'second' of 'Holder' objects>")`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<member 'first' of 'Holder' objects>")`; guards on the value: none
- `member_descriptor.repr.slots` via `arg`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<member 'second' of 'Holder' objects>")`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<member 'first' of 'Holder' objects>")`; guards on the value: none
- `member_descriptor.repr.slots` via `mutated_cell`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<member 'second' of 'Holder' objects>")`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<member 'first' of 'Holder' objects>")`; guards on the value: none
- `member_descriptor.repr.slots` via `global`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<member 'second' of 'Holder' objects>")`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<member 'first' of 'Holder' objects>")`; guards on the value: none
- `member_descriptor.repr.slots` via `default_arg`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<member 'second' of 'Holder' objects>")`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<member 'first' of 'Holder' objects>")`; guards on the value: none
- `member_descriptor.repr.slots` via `attr`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<member 'second' of 'Holder' objects>")`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<member 'first' of 'Holder' objects>")`; guards on the value: none
- `member_descriptor.repr.slots` via `container`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<member 'second' of 'Holder' objects>")`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], "<member 'first' of 'Holder' objects>")`; guards on the value: none
- `property.is` via `closure`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: TYPE_MATCH(L['op']) (identity across sources: pytorch/pytorch#196173)
- `property.is` via `arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: TYPE_MATCH(L['op']) (identity across sources: pytorch/pytorch#196173)
- `property.is` via `mutated_cell`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: TYPE_MATCH(L['op']) (identity across sources: pytorch/pytorch#196173)
- `property.is` via `global`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`; guards on the value: TYPE_MATCH(G['OP']) (identity across sources: pytorch/pytorch#196173)
- `property.is` via `default_arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: TYPE_MATCH(L['op']) (identity across sources: pytorch/pytorch#196173)
- `property.is` via `attr`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: TYPE_MATCH(L['ns'].op) (identity across sources: pytorch/pytorch#196173)
- `property.is` via `container`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: TYPE_MATCH(L['box'][0]) (identity across sources: pytorch/pytorch#196173)
- `tuplegetter.is` via `closure`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: TYPE_MATCH(L['op']) (identity across sources: pytorch/pytorch#196173)
- `tuplegetter.is` via `arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: TYPE_MATCH(L['op']) (identity across sources: pytorch/pytorch#196173)
- `tuplegetter.is` via `mutated_cell`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: TYPE_MATCH(L['op']) (identity across sources: pytorch/pytorch#196173)
- `tuplegetter.is` via `global`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: TYPE_MATCH(G['OP']) (identity across sources: pytorch/pytorch#196173)
- `tuplegetter.is` via `default_arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: TYPE_MATCH(L['op']) (identity across sources: pytorch/pytorch#196173)
- `tuplegetter.is` via `attr`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: TYPE_MATCH(L['ns'].op) (identity across sources: pytorch/pytorch#196173)
- `tuplegetter.is` via `container`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: TYPE_MATCH(L['box'][0]) (identity across sources: pytorch/pytorch#196173)
- `user_object.is` via `closure`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: TYPE_MATCH(L['op']) (identity across sources: pytorch/pytorch#196173)
- `user_object.is` via `arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: TYPE_MATCH(L['op']) (identity across sources: pytorch/pytorch#196173)
- `user_object.is` via `mutated_cell`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: TYPE_MATCH(L['op']) (identity across sources: pytorch/pytorch#196173)
- `user_object.is` via `global`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`; guards on the value: TYPE_MATCH(G['OP']) (identity across sources: pytorch/pytorch#196173)
- `user_object.is` via `default_arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: TYPE_MATCH(L['op']) (identity across sources: pytorch/pytorch#196173)
- `user_object.is` via `attr`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: TYPE_MATCH(L['ns'].op) (identity across sources: pytorch/pytorch#196173)
- `user_object.is` via `container`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: TYPE_MATCH(L['box'][0]) (identity across sources: pytorch/pytorch#196173)
- `bound_method.call.MethodType` via `closure`: expected `T(2, 3)torch.float32[2.0, -4.0, 6.0, 12.0, 15.0, -18.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 7.0, 8.0, -3.0]`; guards on the value: TYPE_MATCH(L['op']), TENSOR_MATCH(L['op'].__self__)
- `bound_method.call.MethodType` via `arg`: expected `T(2, 3)torch.float32[2.0, -4.0, 6.0, 12.0, 15.0, -18.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 7.0, 8.0, -3.0]`; guards on the value: TYPE_MATCH(L['op']), TENSOR_MATCH(L['op'].__self__)
- `bound_method.call.MethodType` via `mutated_cell`: expected `T(2, 3)torch.float32[2.0, -4.0, 6.0, 12.0, 15.0, -18.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 7.0, 8.0, -3.0]`; guards on the value: TYPE_MATCH(L['op']), TENSOR_MATCH(L['op'].__self__)
- `bound_method.call.MethodType` via `global`: expected `T(2, 3)torch.float32[2.0, -4.0, 6.0, 12.0, 15.0, -18.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 7.0, 8.0, -3.0]`; guards on the value: TYPE_MATCH(G['OP']), TENSOR_MATCH(G['OP'].__self__)
- `bound_method.call.MethodType` via `default_arg`: expected `T(2, 3)torch.float32[2.0, -4.0, 6.0, 12.0, 15.0, -18.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 7.0, 8.0, -3.0]`; guards on the value: TYPE_MATCH(L['op']), TENSOR_MATCH(L['op'].__self__)
- `bound_method.call.MethodType` via `attr`: expected `T(2, 3)torch.float32[2.0, -4.0, 6.0, 12.0, 15.0, -18.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 7.0, 8.0, -3.0]`; guards on the value: TYPE_MATCH(L['ns'].op), TENSOR_MATCH(L['ns'].op.__self__)
- `bound_method.call.MethodType` via `container`: expected `T(2, 3)torch.float32[2.0, -4.0, 6.0, 12.0, 15.0, -18.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 7.0, 8.0, -3.0]`; guards on the value: TYPE_MATCH(L['box'][0]), TENSOR_MATCH(L['box'][0].__self__)
- `partial.call.descriptor` via `closure`: expected `T(2, 3)torch.float32[2.0, -4.0, 6.0, 12.0, 15.0, -18.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 7.0, 8.0, -3.0]`; guards on the value: TENSOR_MATCH(L['op'].args[0]), TYPE_MATCH(L['op']), DICT_KEYS_MATCH(L['op'].keywords), SEQUENCE_LENGTH(L['op'].args)
- `partial.call.descriptor` via `arg`: expected `T(2, 3)torch.float32[2.0, -4.0, 6.0, 12.0, 15.0, -18.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 7.0, 8.0, -3.0]`; guards on the value: TENSOR_MATCH(L['op'].args[0]), TYPE_MATCH(L['op']), DICT_KEYS_MATCH(L['op'].keywords), SEQUENCE_LENGTH(L['op'].args)
- `partial.call.descriptor` via `mutated_cell`: expected `T(2, 3)torch.float32[2.0, -4.0, 6.0, 12.0, 15.0, -18.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 7.0, 8.0, -3.0]`; guards on the value: TENSOR_MATCH(L['op'].args[0]), TYPE_MATCH(L['op']), DICT_KEYS_MATCH(L['op'].keywords), SEQUENCE_LENGTH(L['op'].args)
- `partial.call.descriptor` via `global`: expected `T(2, 3)torch.float32[2.0, -4.0, 6.0, 12.0, 15.0, -18.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 7.0, 8.0, -3.0]`; guards on the value: TENSOR_MATCH(G['OP'].args[0]), TYPE_MATCH(G['OP']), DICT_KEYS_MATCH(G['OP'].keywords), SEQUENCE_LENGTH(G['OP'].args)
- `partial.call.descriptor` via `default_arg`: expected `T(2, 3)torch.float32[2.0, -4.0, 6.0, 12.0, 15.0, -18.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 7.0, 8.0, -3.0]`; guards on the value: TENSOR_MATCH(L['op'].args[0]), TYPE_MATCH(L['op']), DICT_KEYS_MATCH(L['op'].keywords), SEQUENCE_LENGTH(L['op'].args)
- `partial.call.descriptor` via `attr`: expected `T(2, 3)torch.float32[2.0, -4.0, 6.0, 12.0, 15.0, -18.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 7.0, 8.0, -3.0]`; guards on the value: TENSOR_MATCH(L['ns'].op.args[0]), TYPE_MATCH(L['ns'].op), DICT_KEYS_MATCH(L['ns'].op.keywords), SEQUENCE_LENGTH(L['ns'].op.args)
- `partial.call.descriptor` via `container`: expected `T(2, 3)torch.float32[2.0, -4.0, 6.0, 12.0, 15.0, -18.0]`, got `T(2, 3)torch.float32[3.0, 0.0, 5.0, 7.0, 8.0, -3.0]`; guards on the value: TENSOR_MATCH(L['box'][0].args[0]), TYPE_MATCH(L['box'][0]), DICT_KEYS_MATCH(L['box'][0].keywords), SEQUENCE_LENGTH(L['box'][0].args)
