# guardcheck report

- `torch`: `2.16.0.dev20261128`
- `torch_git`: `ddee8aabc7a198636608327b97471dc6f767120c`
- `python`: `3.13.15`
- `platform`: `Darwin arm64`
- `guards_method_descriptors`: `True`
- `guards_getset_member_descriptors`: `False`
- `guards_wrapper_descriptors`: `False`

574 runs over 82 cases.

| verdict | runs |
|---|---|
| GRAPH_BREAK | 70 |
| RECOMPILED | 287 |
| RUNTIME | 28 |
| STALE | 189 |

Legend: STALE = wrong result (missing guard), ok = recompiled on a guard failure, rt = one entry serves both values at run time, gb = graph break, vac = vacuous pair, err = error.

| case | closure | arg | mutated_cell | global | default_arg | attr | container |
|---|---|---|---|---|---|---|---|
| `method_descriptor.call.Tensor` | ok | ok | ok | ok | ok | ok | ok |
| `method_descriptor.call.Tensor.dunder` | ok | ok | ok | ok | ok | ok | ok |
| `method_descriptor.call.Tensor.unary` | ok | ok | ok | ok | ok | ok | ok |
| `method_descriptor.call.Tensor.int` | ok | ok | ok | ok | ok | ok | ok |
| `method_descriptor.call.str` | ok | ok | ok | ok | ok | ok | ok |
| `method_descriptor.call.list` | ok | ok | ok | ok | ok | ok | ok |
| `method_descriptor.name.Tensor` | ok | ok | ok | ok | ok | ok | ok |
| `method_descriptor.is.Tensor` | ok | ok | ok | ok | ok | ok | ok |
| `method_descriptor.eq.Tensor` | ok | ok | ok | ok | ok | ok | ok |
| `method_descriptor.hash.Tensor` | ok | ok | ok | ok | ok | ok | ok |
| `method_descriptor.dict_key.Tensor` | ok | ok | ok | ok | ok | ok | ok |
| `method_descriptor.repr.Tensor` | ok | ok | ok | ok | ok | ok | ok |
| `wrapper_descriptor.call` | gb | gb | gb | gb | gb | gb | gb |
| `wrapper_descriptor.call.float` | gb | gb | gb | gb | gb | gb | gb |
| `wrapper_descriptor.name` | rt | rt | rt | rt | rt | rt | rt |
| `wrapper_descriptor.is` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `wrapper_descriptor.eq` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `wrapper_descriptor.hash` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `wrapper_descriptor.dict_key` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `wrapper_descriptor.repr` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `classmethod_descriptor.name` | ok | ok | ok | ok | ok | ok | ok |
| `classmethod_descriptor.is` | ok | ok | ok | ok | ok | ok | ok |
| `classmethod_descriptor.eq` | ok | ok | ok | ok | ok | ok | ok |
| `classmethod_descriptor.hash` | ok | ok | ok | ok | ok | ok | ok |
| `classmethod_descriptor.dict_key` | ok | ok | ok | ok | ok | ok | ok |
| `classmethod_descriptor.repr` | ok | ok | ok | ok | ok | ok | ok |
| `method-wrapper.call.getset` | ok | ok | ok | ok | ok | ok | ok |
| `method-wrapper.call.member` | ok | ok | ok | ok | ok | ok | ok |
| `method-wrapper.call.bound` | gb | gb | gb | gb | gb | gb | gb |
| `method-wrapper.name` | ok | ok | ok | ok | ok | ok | ok |
| `getset_descriptor.get.Tensor` | ok | ok | ok | ok | ok | ok | ok |
| `getset_descriptor.get.Tensor.tensor` | ok | ok | ok | ok | ok | ok | ok |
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
| `getset_descriptor.repr.Tensor` | ok | ok | ok | ok | ok | ok | ok |
| `getset_descriptor.get.function` | ok | ok | ok | ok | ok | ok | ok |
| `getset_descriptor.name.function` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `getset_descriptor.get.dtype` | ok | ok | ok | ok | ok | ok | ok |
| `member_descriptor.get.slots` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `member_descriptor.getattr_by_name.config` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `member_descriptor.get.config` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `member_descriptor.set.slots` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `member_descriptor.get.C-struct` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `member_descriptor.name.slots` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `member_descriptor.is.slots` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
| `member_descriptor.eq.slots` | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** | **STALE** |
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
| `bound_method.call.MethodType` | ok | ok | ok | ok | ok | ok | ok |
| `partial.call.torch` | ok | ok | ok | ok | ok | ok | ok |
| `partial.call.descriptor` | ok | ok | ok | ok | ok | ok | ok |
| `operator_object.call.attrgetter` | gb | gb | gb | gb | gb | gb | gb |
| `operator_object.call.itemgetter` | gb | gb | gb | gb | gb | gb | gb |
| `operator_object.call.methodcaller` | gb | gb | gb | gb | gb | gb | gb |
| `nested_closure.call` | ok | ok | ok | ok | ok | ok | ok |

## Stale results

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
- `getset_descriptor.name.function` via `closure`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__defaults__')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__code__')`; guards on the value: none
- `getset_descriptor.name.function` via `arg`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__defaults__')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__code__')`; guards on the value: none
- `getset_descriptor.name.function` via `mutated_cell`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__defaults__')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__code__')`; guards on the value: none
- `getset_descriptor.name.function` via `global`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__defaults__')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__code__')`; guards on the value: none
- `getset_descriptor.name.function` via `default_arg`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__defaults__')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__code__')`; guards on the value: none
- `getset_descriptor.name.function` via `attr`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__defaults__')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__code__')`; guards on the value: none
- `getset_descriptor.name.function` via `container`: expected `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__defaults__')`, got `(T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0], '__code__')`; guards on the value: none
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
- `member_descriptor.set.slots` via `closure`: expected `T(2, 3)torch.float32[-7.0, -10.0, -5.0, -4.0, -3.0, -14.0]`, got `T(2, 3)torch.float32[5.0, 2.0, 7.0, 8.0, 9.0, -2.0]`; guards on the value: none
- `member_descriptor.set.slots` via `arg`: expected `T(2, 3)torch.float32[-7.0, -10.0, -5.0, -4.0, -3.0, -14.0]`, got `T(2, 3)torch.float32[5.0, 2.0, 7.0, 8.0, 9.0, -2.0]`; guards on the value: none
- `member_descriptor.set.slots` via `mutated_cell`: expected `T(2, 3)torch.float32[-7.0, -10.0, -5.0, -4.0, -3.0, -14.0]`, got `T(2, 3)torch.float32[5.0, 2.0, 7.0, 8.0, 9.0, -2.0]`; guards on the value: none
- `member_descriptor.set.slots` via `global`: expected `T(2, 3)torch.float32[-7.0, -10.0, -5.0, -4.0, -3.0, -14.0]`, got `T(2, 3)torch.float32[5.0, 2.0, 7.0, 8.0, 9.0, -2.0]`; guards on the value: none
- `member_descriptor.set.slots` via `default_arg`: expected `T(2, 3)torch.float32[-7.0, -10.0, -5.0, -4.0, -3.0, -14.0]`, got `T(2, 3)torch.float32[5.0, 2.0, 7.0, 8.0, 9.0, -2.0]`; guards on the value: none
- `member_descriptor.set.slots` via `attr`: expected `T(2, 3)torch.float32[-7.0, -10.0, -5.0, -4.0, -3.0, -14.0]`, got `T(2, 3)torch.float32[5.0, 2.0, 7.0, 8.0, 9.0, -2.0]`; guards on the value: none
- `member_descriptor.set.slots` via `container`: expected `T(2, 3)torch.float32[-7.0, -10.0, -5.0, -4.0, -3.0, -14.0]`, got `T(2, 3)torch.float32[5.0, 2.0, 7.0, 8.0, 9.0, -2.0]`; guards on the value: none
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
- `member_descriptor.eq.slots` via `closure`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `member_descriptor.eq.slots` via `arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `member_descriptor.eq.slots` via `mutated_cell`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `member_descriptor.eq.slots` via `global`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `member_descriptor.eq.slots` via `default_arg`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `member_descriptor.eq.slots` via `attr`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
- `member_descriptor.eq.slots` via `container`: expected `T(2, 3)torch.float32[3.0, 0.0, 5.0, 6.0, 7.0, -4.0]`, got `T(2, 3)torch.float32[2.0, -1.0, 4.0, 5.0, 6.0, -5.0]`; guards on the value: none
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
