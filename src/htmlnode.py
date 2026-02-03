class HTMLNode:
    def __init__(self, tag=None, value=None, children=None, props=None) -> None:
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError

    def props_to_html(self):
        html = ""
        if self.props:
            for key, val in self.props.items():
                html += f' {key}="{val}"'
        return html

    def __repr__(self) -> str:
        to_print = f"""
        tag: {self.tag}
        value: {self.value}
        children: {self.children}
        props: {self.props}"""
        return to_print
