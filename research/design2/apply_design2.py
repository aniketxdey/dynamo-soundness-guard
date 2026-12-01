# AI-assisted: written with Claude Code (Claude Opus 5.5), reviewed by the team.
"""Prototype of fix design 2 (lazy, use-site guards), for comparison only.

Applies in place to an installed nightly (unpatched) torch/_dynamo:
  builder.py      getset/member descriptors keep their source, no guard at build
  descriptors.py  ID_MATCH installed when __name__, __objclass__, hash, ==,
                  repr, __get__ or __set__ of a sourced descriptor is used

Usage: python apply_design2.py <site-packages>/torch/_dynamo/variables
"""
import sys
from pathlib import Path

root = Path(sys.argv[1])
b = root / "builder.py"
s = b.read_text()
s = s.replace("            return GetSetDescriptorVariable(value)\n", "            return GetSetDescriptorVariable(value, source=self.source)\n", 1)
s = s.replace("            return MemberDescriptorVariable(value)\n", "            return MemberDescriptorVariable(value, source=self.source)\n", 1)
b.write_text(s)

d = root / "descriptors.py"
s = d.read_text()
s = s.replace("from ..source import AttrSource, TypeMROSource, TypeSource",
              "from ..source import AttrSource, TypeMROSource, TypeSource, is_constant_source")
s = s.replace('''    tp_members = {
        "__objclass__": Member(
            getset_build(lambda s: s.descriptor.__objclass__), readonly_setter
        ),
        "__name__": Member(
            getset_build(lambda s: s.descriptor.__name__), readonly_setter
        ),
    }
''', '''    tp_members = {
        "__objclass__": Member(
            getset_build(lambda s: (s._guard_identity(), s.descriptor.__objclass__)[1]), readonly_setter
        ),
        "__name__": Member(
            getset_build(lambda s: (s._guard_identity(), s.descriptor.__name__)[1]), readonly_setter
        ),
    }

    def _guard_identity(self) -> None:
        if self.source is not None and not is_constant_source(self.source):
            install_guard(self.source.make_guard(GuardBuilder.ID_MATCH))

    def tp_hash_impl(self, tx):
        self._guard_identity()
        return super().tp_hash_impl(tx)
''', 1)
# == on getset descriptors
s = s.replace('''        from .object_protocol import python_constant_richcompare_impl

        return python_constant_richcompare_impl(self, tx, other, op)

    def tp_descr_set_impl(''', '''        from .object_protocol import python_constant_richcompare_impl

        self._guard_identity()
        if isinstance(other, DescriptorVariable):
            other._guard_identity()
        return python_constant_richcompare_impl(self, tx, other, op)

    def tp_descr_set_impl(''', 1)
# member: repr, __get__, __set__
s = s.replace('''        # member_repr: https://github.com/python/cpython/blob/v3.13.3/Objects/descrobject.c#L57-L62
        return descr_repr(tx, self.descriptor, "member")''', '''        # member_repr: https://github.com/python/cpython/blob/v3.13.3/Objects/descrobject.c#L57-L62
        self._guard_identity()
        return descr_repr(tx, self.descriptor, "member")''', 1)
s = s.replace('''        # Mirrors member_get which calls PyMember_GetOne to read the
        # C struct field.
        # https://github.com/python/cpython/blob/3.13/Objects/descrobject.c#L162-L180
        if obj is None:''', '''        # Mirrors member_get which calls PyMember_GetOne to read the
        # C struct field.
        # https://github.com/python/cpython/blob/3.13/Objects/descrobject.c#L162-L180
        self._guard_identity()
        if obj is None:''', 1)
s = s.replace('''        # https://github.com/python/cpython/blob/3.13/Objects/descrobject.c#L180-L196
        _check_descriptor_obj_type(tx, self.descriptor, obj)''', '''        # https://github.com/python/cpython/blob/3.13/Objects/descrobject.c#L180-L196
        self._guard_identity()
        _check_descriptor_obj_type(tx, self.descriptor, obj)''', 1)
d.write_text(s)
print("design 2 applied:", s.count("_guard_identity()"), "use sites guarded")
