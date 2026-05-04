class Field:
    def __init__(self, name, optional=False, default=None, ref=None):
        self.name = name
        self.optional = optional
        self.default = default
        self.ref = ref  # entity reference


class Schema:
    def __init__(self, name, fields):
        self.name = name
        self.fields = fields

    def field_count(self):
        return len(self.fields)