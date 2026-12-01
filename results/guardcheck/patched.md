# guardcheck report

- `torch`: `2.16.0.dev20261128`
- `torch_git`: `ddee8aabc7a198636608327b97471dc6f767120c`
- `python`: `3.13.15`
- `platform`: `Darwin arm64`
- `guards_method_descriptors`: `True`
- `guards_getset_member_descriptors`: `True`
- `guards_wrapper_descriptors`: `True`

574 runs over 82 cases.

| verdict | runs |
|---|---|
| GRAPH_BREAK | 70 |
| RECOMPILED | 476 |
| RUNTIME | 7 |
| STALE | 21 |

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
| `wrapper_descriptor.name` | ok | ok | ok | ok | ok | ok | ok |
| `wrapper_descriptor.is` | ok | ok | ok | ok | ok | ok | ok |
| `wrapper_descriptor.eq` | ok | ok | ok | ok | ok | ok | ok |
| `wrapper_descriptor.hash` | ok | ok | ok | ok | ok | ok | ok |
| `wrapper_descriptor.dict_key` | ok | ok | ok | ok | ok | ok | ok |
| `wrapper_descriptor.repr` | ok | ok | ok | ok | ok | ok | ok |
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
| `getset_descriptor.getattr_by_name` | ok | ok | ok | ok | ok | ok | ok |
| `getset_descriptor.qualname` | ok | ok | ok | ok | ok | ok | ok |
| `getset_descriptor.objclass` | ok | ok | ok | ok | ok | ok | ok |
| `getset_descriptor.doc` | ok | ok | ok | ok | ok | ok | ok |
| `getset_descriptor.id` | ok | ok | ok | ok | ok | ok | ok |
| `getset_descriptor.name.Tensor` | ok | ok | ok | ok | ok | ok | ok |
| `getset_descriptor.is.Tensor` | ok | ok | ok | ok | ok | ok | ok |
| `getset_descriptor.eq.Tensor` | ok | ok | ok | ok | ok | ok | ok |
| `getset_descriptor.hash.Tensor` | ok | ok | ok | ok | ok | ok | ok |
| `getset_descriptor.dict_key.Tensor` | ok | ok | ok | ok | ok | ok | ok |
| `getset_descriptor.repr.Tensor` | ok | ok | ok | ok | ok | ok | ok |
| `getset_descriptor.get.function` | ok | ok | ok | ok | ok | ok | ok |
| `getset_descriptor.name.function` | ok | ok | ok | ok | ok | ok | ok |
| `getset_descriptor.get.dtype` | ok | ok | ok | ok | ok | ok | ok |
| `member_descriptor.get.slots` | ok | ok | ok | ok | ok | ok | ok |
| `member_descriptor.getattr_by_name.config` | ok | ok | ok | ok | ok | ok | ok |
| `member_descriptor.get.config` | ok | ok | ok | ok | ok | ok | ok |
| `member_descriptor.set.slots` | ok | ok | ok | ok | ok | ok | ok |
| `member_descriptor.get.C-struct` | ok | ok | ok | ok | ok | ok | ok |
| `member_descriptor.name.slots` | ok | ok | ok | ok | ok | ok | ok |
| `member_descriptor.is.slots` | ok | ok | ok | ok | ok | ok | ok |
| `member_descriptor.eq.slots` | ok | ok | ok | ok | ok | ok | ok |
| `member_descriptor.hash.slots` | ok | ok | ok | ok | ok | ok | ok |
| `member_descriptor.dict_key.slots` | ok | ok | ok | ok | ok | ok | ok |
| `member_descriptor.repr.slots` | ok | ok | ok | ok | ok | ok | ok |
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
