
class HTMLNode:

    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError

    def props_to_html(self):
        if self.props is None:
            return ""

        formatted = ""

        for key, value in self.props.items():
            formatted += f' {key}="{value}"'

        return formatted
    
    def __repr__(self):
        return f"{self.tag} {self.value} {self.children} {self.props}"

class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None):
        super().__init__(tag, value, None, props)

    def to_html(self):
        html_props = self.props_to_html()

        if self.value is None:
            raise ValueError
        if self.tag is None:
            return f"{self.value}"
        
        return f"<{self.tag}{html_props}>{self.value}</{self.tag}>"

    def __repr__(self):
        return f"{self.tag} {self.value} {self.props}"

    


    
