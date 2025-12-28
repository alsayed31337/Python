# Custom
from .tokenizer import TOKEN
from ..core.tokenstream import TokenStream
from ..core.token import Token

class FunctionTypes:
    CONST = "FT_CONST"
    NORMAL = "FT_NORMAL"
    UNKNOWN = "FT_UNKNOWN"

    def __init__(self):
        pass


FUNCTIONS = FunctionTypes()

class Cleaner():
    globalVariables = []
    functions = []
    varDeclareToken = None
    startExprBlockCounter = 0

    def __init__(self, tokens: TokenStream):
        self.tokens = tokens
        self.tokensLength = self.tokens.len()

    def clean(self):
        return self.tokens

    def printTokens(self):
        third_previous_token = None
        second_previous_token = None
        previous_token = None
        token = None
        index = 0
        while self.tokensLength > index:
            token = self.tokens.peek(index)
            if self.tokensLength - 1 > index:
                next_token = self.tokens.peek(index+1)
            if self.tokensLength - 2 > index:
                second_next_token = self.tokens.peek(index+2)

            if index >= 1:
                previous_token = self.tokens.peek(index-1)
            if index >= 2:
                second_previous_token = self.tokens.peek(index-2)
            if index >= 2:
                third_previous_token = self.tokens.peek(index-3)

            # Seperate variables
            if token.text in ["var", "let"]:
                self.startExprBlockCounter = 0
                self.varDeclareToken = token

            if self.varDeclareToken is not None:
                if token.type == TOKEN.SEMICOLON:
                    self.varDeclareToken = None
                elif token.type == TOKEN.START_EXPR or token.type == TOKEN.START_BLOCK:
                    self.startExprBlockCounter += 1
                elif token.type == TOKEN.END_EXPR or token.type == TOKEN.END_BLOCK:
                    self.startExprBlockCounter -= 1
                elif self.startExprBlockCounter == 0:
                    if second_next_token is not None and token.type == TOKEN.COMMA and second_next_token.type == TOKEN.EQUALS:
                        tempToken = Token(TOKEN.SEMICOLON, ";", previous=token.previous, next=token.next, parent=token.parent)
                        self.tokens.replace(tempToken, index)
                        tempToken = Token(TOKEN.RESERVED, self.varDeclareToken.text)
                        self.tokens.insert(tempToken, index+1)
                        continue
            
            # if 500 >= index:
            #     print(f"{token.type} - {token.text}", self.startExprBlockCounter, self.varDeclareToken is not None, token.type == TOKEN.COMMA, second_next_token.type == TOKEN.EQUALS, token.type == TOKEN.COMMA and second_next_token.type == TOKEN.EQUALS)
            #     index += 1
            #     continue
            # print()
            # print("================================================")
            # print("================================================")
            # print("================================================")
            # print()
            # return

            if token.type != TOKEN.SEMICOLON and token.text == ";":
                print(vars(token))
            index += 1
            continue

            # unHex
            if token.type == TOKEN.WORD and token.text[:2] == "0x":
                token.text = str(int(token.text, 0))
                self.tokens.replace(token, index)
                index += 1
                continue

            # ![] and !![] to false and true
            if token.text == "]" and previous_token.text == "[" and second_previous_token.text == "!":
                if third_previous_token.text == "!":
                    tempToken = Token(TOKEN.RAW, "true", previous=third_previous_token.previous, next=token.next, parent=token.parent) # token
                    self.tokens.replace(tempToken, index-3)
                    self.tokens.delete(index - 2, index)
                    self.tokensLength = self.tokens.len()
                    index += 1
                else:
                    tempToken = Token(TOKEN.RAW, "false", previous=second_previous_token.previous, next=token.next, parent=token.parent) # token
                    self.tokens.replace(tempToken, index - 2)
                    self.tokens.delete(index - 1, index)
                    self.tokensLength = self.tokens.len()
                    index += 1
                continue

            # unquote object keys if possible 
            if second_previous_token is not None and second_previous_token.text in ["{", ","] and \
                    previous_token.type == TOKEN.STRING and token.text == ":" and \
                    not any([forbiddenChar in previous_token.text for forbiddenChar in ["-", " "]]):
                tempToken = Token(TOKEN.STRING, previous_token.text[1:-1], previous=previous_token.previous, next=previous_token.next, parent=previous_token.parent) # token
                self.tokens.replace(tempToken, index - 1)
                index += 1
                continue
            
            # changing from [""] to .
            if third_previous_token is not None and third_previous_token.text not in [":", "}"] and second_previous_token.text == "[" and token.text == "]" \
                    and previous_token.type == TOKEN.STRING and \
                    not any([forbiddenChar in previous_token.text for forbiddenChar in ["-", " "]]):
                tempToken = Token(TOKEN.WORD, previous_token.text[1:-1], previous=previous_token.previous, next=previous_token.next, parent=previous_token.parent)
                self.tokens.replace(tempToken, index - 1)
                tempToken = Token(TOKEN.DOT, ".", previous=None, next=None, parent=None)
                self.tokens.replace(tempToken, index - 2)
                self.tokens.delete(index)
                self.tokensLength = self.tokens.len()
                index += 1
                continue
            
            index += 1