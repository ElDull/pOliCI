# Generated from grammar/OciPolicy.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,40,197,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,2,19,7,19,2,20,
        7,20,2,21,7,21,2,22,7,22,1,0,1,0,3,0,49,8,0,1,1,1,1,1,1,1,1,1,1,
        1,1,1,2,1,2,1,3,1,3,1,3,3,3,62,8,3,1,3,3,3,65,8,3,1,3,1,3,1,3,1,
        3,1,3,1,3,3,3,73,8,3,1,4,1,4,1,5,1,5,1,6,1,6,1,6,3,6,82,8,6,1,7,
        1,7,1,7,1,7,1,8,1,8,1,8,5,8,91,8,8,10,8,12,8,94,9,8,1,9,1,9,1,10,
        1,10,1,11,1,11,1,12,1,12,1,12,1,12,1,12,1,12,1,12,3,12,109,8,12,
        1,13,1,13,1,13,5,13,114,8,13,10,13,12,13,117,9,13,1,14,1,14,1,14,
        1,15,1,15,1,15,1,15,1,15,1,15,1,15,1,15,1,15,1,15,1,15,3,15,133,
        8,15,1,16,1,16,1,16,5,16,138,8,16,10,16,12,16,141,9,16,1,17,1,17,
        1,17,1,17,3,17,147,8,17,1,17,1,17,1,17,1,17,3,17,153,8,17,1,17,1,
        17,1,17,1,17,1,17,1,17,3,17,161,8,17,1,18,1,18,1,18,5,18,166,8,18,
        10,18,12,18,169,9,18,1,19,1,19,1,20,1,20,1,20,1,20,3,20,177,8,20,
        1,20,1,20,1,20,1,20,3,20,183,8,20,1,20,1,20,1,20,1,20,1,20,1,20,
        3,20,191,8,20,1,21,1,21,1,22,1,22,1,22,0,0,23,0,2,4,6,8,10,12,14,
        16,18,20,22,24,26,28,30,32,34,36,38,40,42,44,0,6,2,0,6,7,14,14,1,
        0,1,4,1,0,6,10,1,0,21,24,1,0,34,35,2,0,1,25,34,34,197,0,48,1,0,0,
        0,2,50,1,0,0,0,4,56,1,0,0,0,6,58,1,0,0,0,8,74,1,0,0,0,10,76,1,0,
        0,0,12,81,1,0,0,0,14,83,1,0,0,0,16,87,1,0,0,0,18,95,1,0,0,0,20,97,
        1,0,0,0,22,99,1,0,0,0,24,108,1,0,0,0,26,110,1,0,0,0,28,118,1,0,0,
        0,30,132,1,0,0,0,32,134,1,0,0,0,34,160,1,0,0,0,36,162,1,0,0,0,38,
        170,1,0,0,0,40,190,1,0,0,0,42,192,1,0,0,0,44,194,1,0,0,0,46,49,3,
        2,1,0,47,49,3,6,3,0,48,46,1,0,0,0,48,47,1,0,0,0,49,1,1,0,0,0,50,
        51,5,5,0,0,51,52,3,4,2,0,52,53,3,42,21,0,53,54,5,19,0,0,54,55,3,
        44,22,0,55,3,1,0,0,0,56,57,7,0,0,0,57,5,1,0,0,0,58,59,3,8,4,0,59,
        61,3,10,5,0,60,62,3,12,6,0,61,60,1,0,0,0,61,62,1,0,0,0,62,64,1,0,
        0,0,63,65,3,14,7,0,64,63,1,0,0,0,64,65,1,0,0,0,65,66,1,0,0,0,66,
        67,5,11,0,0,67,68,3,18,9,0,68,69,3,20,10,0,69,70,5,12,0,0,70,72,
        3,24,12,0,71,73,3,28,14,0,72,71,1,0,0,0,72,73,1,0,0,0,73,7,1,0,0,
        0,74,75,7,1,0,0,75,9,1,0,0,0,76,77,7,2,0,0,77,11,1,0,0,0,78,82,3,
        16,8,0,79,80,5,20,0,0,80,82,3,44,22,0,81,78,1,0,0,0,81,79,1,0,0,
        0,82,13,1,0,0,0,83,84,5,13,0,0,84,85,5,14,0,0,85,86,3,42,21,0,86,
        15,1,0,0,0,87,92,3,42,21,0,88,89,5,28,0,0,89,91,3,42,21,0,90,88,
        1,0,0,0,91,94,1,0,0,0,92,90,1,0,0,0,92,93,1,0,0,0,93,17,1,0,0,0,
        94,92,1,0,0,0,95,96,7,3,0,0,96,19,1,0,0,0,97,98,3,22,11,0,98,21,
        1,0,0,0,99,100,7,4,0,0,100,23,1,0,0,0,101,109,5,14,0,0,102,103,5,
        15,0,0,103,104,5,20,0,0,104,109,3,44,22,0,105,106,5,15,0,0,106,109,
        3,26,13,0,107,109,5,25,0,0,108,101,1,0,0,0,108,102,1,0,0,0,108,105,
        1,0,0,0,108,107,1,0,0,0,109,25,1,0,0,0,110,115,3,42,21,0,111,112,
        5,29,0,0,112,114,3,42,21,0,113,111,1,0,0,0,114,117,1,0,0,0,115,113,
        1,0,0,0,115,116,1,0,0,0,116,27,1,0,0,0,117,115,1,0,0,0,118,119,5,
        16,0,0,119,120,3,30,15,0,120,29,1,0,0,0,121,122,5,17,0,0,122,123,
        5,26,0,0,123,124,3,32,16,0,124,125,5,27,0,0,125,133,1,0,0,0,126,
        127,5,18,0,0,127,128,5,26,0,0,128,129,3,32,16,0,129,130,5,27,0,0,
        130,133,1,0,0,0,131,133,3,40,20,0,132,121,1,0,0,0,132,126,1,0,0,
        0,132,131,1,0,0,0,133,31,1,0,0,0,134,139,3,34,17,0,135,136,5,28,
        0,0,136,138,3,34,17,0,137,135,1,0,0,0,138,141,1,0,0,0,139,137,1,
        0,0,0,139,140,1,0,0,0,140,33,1,0,0,0,141,139,1,0,0,0,142,143,3,36,
        18,0,143,146,5,31,0,0,144,147,5,36,0,0,145,147,3,44,22,0,146,144,
        1,0,0,0,146,145,1,0,0,0,147,161,1,0,0,0,148,149,3,36,18,0,149,152,
        5,32,0,0,150,153,5,36,0,0,151,153,3,44,22,0,152,150,1,0,0,0,152,
        151,1,0,0,0,153,161,1,0,0,0,154,155,3,36,18,0,155,156,5,37,0,0,156,
        161,1,0,0,0,157,158,3,36,18,0,158,159,5,38,0,0,159,161,1,0,0,0,160,
        142,1,0,0,0,160,148,1,0,0,0,160,154,1,0,0,0,160,157,1,0,0,0,161,
        35,1,0,0,0,162,167,3,38,19,0,163,164,5,30,0,0,164,166,3,38,19,0,
        165,163,1,0,0,0,166,169,1,0,0,0,167,165,1,0,0,0,167,168,1,0,0,0,
        168,37,1,0,0,0,169,167,1,0,0,0,170,171,7,5,0,0,171,39,1,0,0,0,172,
        173,3,36,18,0,173,176,5,31,0,0,174,177,5,36,0,0,175,177,3,44,22,
        0,176,174,1,0,0,0,176,175,1,0,0,0,177,191,1,0,0,0,178,179,3,36,18,
        0,179,182,5,32,0,0,180,183,5,36,0,0,181,183,3,44,22,0,182,180,1,
        0,0,0,182,181,1,0,0,0,183,191,1,0,0,0,184,185,3,36,18,0,185,186,
        5,37,0,0,186,191,1,0,0,0,187,188,3,36,18,0,188,189,5,38,0,0,189,
        191,1,0,0,0,190,172,1,0,0,0,190,178,1,0,0,0,190,184,1,0,0,0,190,
        187,1,0,0,0,191,41,1,0,0,0,192,193,5,34,0,0,193,43,1,0,0,0,194,195,
        5,33,0,0,195,45,1,0,0,0,17,48,61,64,72,81,92,108,115,132,139,146,
        152,160,167,176,182,190
    ]

class OciPolicyParser ( Parser ):

    grammarFileName = "OciPolicy.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "'{'", "'}'", "','", "':'", 
                     "'.'", "'='", "'!='" ]

    symbolicNames = [ "<INVALID>", "ALLOW", "DENY", "ENDORSE", "ADMIT", 
                      "DEFINE", "GROUP", "DYNAMIC_GROUP", "ANY_USER", "ANY_GROUP", 
                      "SERVICE", "TO", "IN", "OF", "TENANCY", "COMPARTMENT", 
                      "WHERE", "ALL", "ANY", "AS", "ID", "INSPECT", "READ", 
                      "USE", "MANAGE", "ANY_TENANCY", "LBRACE", "RBRACE", 
                      "COMMA", "COLON", "DOT", "EQ", "NEQ", "OCID", "IDENTIFIER", 
                      "ALL_RESOURCES", "STRING", "REGEX_MATCH", "NEQ_REGEX_MATCH", 
                      "WS", "NEWLINE" ]

    RULE_policyStatement = 0
    RULE_defineStatement = 1
    RULE_definableType = 2
    RULE_accessStatement = 3
    RULE_effect = 4
    RULE_subject = 5
    RULE_principalSpec = 6
    RULE_admitSpec = 7
    RULE_principalList = 8
    RULE_verb = 9
    RULE_resource = 10
    RULE_resourceId = 11
    RULE_location = 12
    RULE_compartmentPath = 13
    RULE_whereClause = 14
    RULE_condition = 15
    RULE_conditionList = 16
    RULE_conditionExpr = 17
    RULE_conditionLhs = 18
    RULE_conditionIdentifier = 19
    RULE_singleCondition = 20
    RULE_identifier = 21
    RULE_ocid = 22

    ruleNames =  [ "policyStatement", "defineStatement", "definableType", 
                   "accessStatement", "effect", "subject", "principalSpec", 
                   "admitSpec", "principalList", "verb", "resource", "resourceId", 
                   "location", "compartmentPath", "whereClause", "condition", 
                   "conditionList", "conditionExpr", "conditionLhs", "conditionIdentifier", 
                   "singleCondition", "identifier", "ocid" ]

    EOF = Token.EOF
    ALLOW=1
    DENY=2
    ENDORSE=3
    ADMIT=4
    DEFINE=5
    GROUP=6
    DYNAMIC_GROUP=7
    ANY_USER=8
    ANY_GROUP=9
    SERVICE=10
    TO=11
    IN=12
    OF=13
    TENANCY=14
    COMPARTMENT=15
    WHERE=16
    ALL=17
    ANY=18
    AS=19
    ID=20
    INSPECT=21
    READ=22
    USE=23
    MANAGE=24
    ANY_TENANCY=25
    LBRACE=26
    RBRACE=27
    COMMA=28
    COLON=29
    DOT=30
    EQ=31
    NEQ=32
    OCID=33
    IDENTIFIER=34
    ALL_RESOURCES=35
    STRING=36
    REGEX_MATCH=37
    NEQ_REGEX_MATCH=38
    WS=39
    NEWLINE=40

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class PolicyStatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def defineStatement(self):
            return self.getTypedRuleContext(OciPolicyParser.DefineStatementContext,0)


        def accessStatement(self):
            return self.getTypedRuleContext(OciPolicyParser.AccessStatementContext,0)


        def getRuleIndex(self):
            return OciPolicyParser.RULE_policyStatement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPolicyStatement" ):
                listener.enterPolicyStatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPolicyStatement" ):
                listener.exitPolicyStatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPolicyStatement" ):
                return visitor.visitPolicyStatement(self)
            else:
                return visitor.visitChildren(self)




    def policyStatement(self):

        localctx = OciPolicyParser.PolicyStatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_policyStatement)
        try:
            self.state = 48
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [5]:
                self.enterOuterAlt(localctx, 1)
                self.state = 46
                self.defineStatement()
                pass
            elif token in [1, 2, 3, 4]:
                self.enterOuterAlt(localctx, 2)
                self.state = 47
                self.accessStatement()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DefineStatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser
            self.alias = None # IdentifierContext
            self.value = None # OcidContext

        def DEFINE(self):
            return self.getToken(OciPolicyParser.DEFINE, 0)

        def definableType(self):
            return self.getTypedRuleContext(OciPolicyParser.DefinableTypeContext,0)


        def AS(self):
            return self.getToken(OciPolicyParser.AS, 0)

        def identifier(self):
            return self.getTypedRuleContext(OciPolicyParser.IdentifierContext,0)


        def ocid(self):
            return self.getTypedRuleContext(OciPolicyParser.OcidContext,0)


        def getRuleIndex(self):
            return OciPolicyParser.RULE_defineStatement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDefineStatement" ):
                listener.enterDefineStatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDefineStatement" ):
                listener.exitDefineStatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDefineStatement" ):
                return visitor.visitDefineStatement(self)
            else:
                return visitor.visitChildren(self)




    def defineStatement(self):

        localctx = OciPolicyParser.DefineStatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_defineStatement)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 50
            self.match(OciPolicyParser.DEFINE)
            self.state = 51
            self.definableType()
            self.state = 52
            localctx.alias = self.identifier()
            self.state = 53
            self.match(OciPolicyParser.AS)
            self.state = 54
            localctx.value = self.ocid()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DefinableTypeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def TENANCY(self):
            return self.getToken(OciPolicyParser.TENANCY, 0)

        def GROUP(self):
            return self.getToken(OciPolicyParser.GROUP, 0)

        def DYNAMIC_GROUP(self):
            return self.getToken(OciPolicyParser.DYNAMIC_GROUP, 0)

        def getRuleIndex(self):
            return OciPolicyParser.RULE_definableType

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDefinableType" ):
                listener.enterDefinableType(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDefinableType" ):
                listener.exitDefinableType(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDefinableType" ):
                return visitor.visitDefinableType(self)
            else:
                return visitor.visitChildren(self)




    def definableType(self):

        localctx = OciPolicyParser.DefinableTypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_definableType)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 56
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 16576) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AccessStatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def effect(self):
            return self.getTypedRuleContext(OciPolicyParser.EffectContext,0)


        def subject(self):
            return self.getTypedRuleContext(OciPolicyParser.SubjectContext,0)


        def TO(self):
            return self.getToken(OciPolicyParser.TO, 0)

        def verb(self):
            return self.getTypedRuleContext(OciPolicyParser.VerbContext,0)


        def resource(self):
            return self.getTypedRuleContext(OciPolicyParser.ResourceContext,0)


        def IN(self):
            return self.getToken(OciPolicyParser.IN, 0)

        def location(self):
            return self.getTypedRuleContext(OciPolicyParser.LocationContext,0)


        def principalSpec(self):
            return self.getTypedRuleContext(OciPolicyParser.PrincipalSpecContext,0)


        def admitSpec(self):
            return self.getTypedRuleContext(OciPolicyParser.AdmitSpecContext,0)


        def whereClause(self):
            return self.getTypedRuleContext(OciPolicyParser.WhereClauseContext,0)


        def getRuleIndex(self):
            return OciPolicyParser.RULE_accessStatement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAccessStatement" ):
                listener.enterAccessStatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAccessStatement" ):
                listener.exitAccessStatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAccessStatement" ):
                return visitor.visitAccessStatement(self)
            else:
                return visitor.visitChildren(self)




    def accessStatement(self):

        localctx = OciPolicyParser.AccessStatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_accessStatement)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 58
            self.effect()
            self.state = 59
            self.subject()
            self.state = 61
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==20 or _la==34:
                self.state = 60
                self.principalSpec()


            self.state = 64
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==13:
                self.state = 63
                self.admitSpec()


            self.state = 66
            self.match(OciPolicyParser.TO)
            self.state = 67
            self.verb()
            self.state = 68
            self.resource()
            self.state = 69
            self.match(OciPolicyParser.IN)
            self.state = 70
            self.location()
            self.state = 72
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==16:
                self.state = 71
                self.whereClause()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class EffectContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ALLOW(self):
            return self.getToken(OciPolicyParser.ALLOW, 0)

        def DENY(self):
            return self.getToken(OciPolicyParser.DENY, 0)

        def ENDORSE(self):
            return self.getToken(OciPolicyParser.ENDORSE, 0)

        def ADMIT(self):
            return self.getToken(OciPolicyParser.ADMIT, 0)

        def getRuleIndex(self):
            return OciPolicyParser.RULE_effect

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterEffect" ):
                listener.enterEffect(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitEffect" ):
                listener.exitEffect(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEffect" ):
                return visitor.visitEffect(self)
            else:
                return visitor.visitChildren(self)




    def effect(self):

        localctx = OciPolicyParser.EffectContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_effect)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 74
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 30) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SubjectContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def GROUP(self):
            return self.getToken(OciPolicyParser.GROUP, 0)

        def DYNAMIC_GROUP(self):
            return self.getToken(OciPolicyParser.DYNAMIC_GROUP, 0)

        def ANY_USER(self):
            return self.getToken(OciPolicyParser.ANY_USER, 0)

        def ANY_GROUP(self):
            return self.getToken(OciPolicyParser.ANY_GROUP, 0)

        def SERVICE(self):
            return self.getToken(OciPolicyParser.SERVICE, 0)

        def getRuleIndex(self):
            return OciPolicyParser.RULE_subject

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSubject" ):
                listener.enterSubject(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSubject" ):
                listener.exitSubject(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSubject" ):
                return visitor.visitSubject(self)
            else:
                return visitor.visitChildren(self)




    def subject(self):

        localctx = OciPolicyParser.SubjectContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_subject)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 76
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 1984) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PrincipalSpecContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser
            self.principalOcid = None # OcidContext

        def principalList(self):
            return self.getTypedRuleContext(OciPolicyParser.PrincipalListContext,0)


        def ID(self):
            return self.getToken(OciPolicyParser.ID, 0)

        def ocid(self):
            return self.getTypedRuleContext(OciPolicyParser.OcidContext,0)


        def getRuleIndex(self):
            return OciPolicyParser.RULE_principalSpec

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPrincipalSpec" ):
                listener.enterPrincipalSpec(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPrincipalSpec" ):
                listener.exitPrincipalSpec(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrincipalSpec" ):
                return visitor.visitPrincipalSpec(self)
            else:
                return visitor.visitChildren(self)




    def principalSpec(self):

        localctx = OciPolicyParser.PrincipalSpecContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_principalSpec)
        try:
            self.state = 81
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [34]:
                self.enterOuterAlt(localctx, 1)
                self.state = 78
                self.principalList()
                pass
            elif token in [20]:
                self.enterOuterAlt(localctx, 2)
                self.state = 79
                self.match(OciPolicyParser.ID)
                self.state = 80
                localctx.principalOcid = self.ocid()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AdmitSpecContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser
            self.sourceTenancy = None # IdentifierContext

        def OF(self):
            return self.getToken(OciPolicyParser.OF, 0)

        def TENANCY(self):
            return self.getToken(OciPolicyParser.TENANCY, 0)

        def identifier(self):
            return self.getTypedRuleContext(OciPolicyParser.IdentifierContext,0)


        def getRuleIndex(self):
            return OciPolicyParser.RULE_admitSpec

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAdmitSpec" ):
                listener.enterAdmitSpec(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAdmitSpec" ):
                listener.exitAdmitSpec(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAdmitSpec" ):
                return visitor.visitAdmitSpec(self)
            else:
                return visitor.visitChildren(self)




    def admitSpec(self):

        localctx = OciPolicyParser.AdmitSpecContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_admitSpec)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 83
            self.match(OciPolicyParser.OF)
            self.state = 84
            self.match(OciPolicyParser.TENANCY)
            self.state = 85
            localctx.sourceTenancy = self.identifier()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PrincipalListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def identifier(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(OciPolicyParser.IdentifierContext)
            else:
                return self.getTypedRuleContext(OciPolicyParser.IdentifierContext,i)


        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(OciPolicyParser.COMMA)
            else:
                return self.getToken(OciPolicyParser.COMMA, i)

        def getRuleIndex(self):
            return OciPolicyParser.RULE_principalList

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPrincipalList" ):
                listener.enterPrincipalList(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPrincipalList" ):
                listener.exitPrincipalList(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrincipalList" ):
                return visitor.visitPrincipalList(self)
            else:
                return visitor.visitChildren(self)




    def principalList(self):

        localctx = OciPolicyParser.PrincipalListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_principalList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 87
            self.identifier()
            self.state = 92
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==28:
                self.state = 88
                self.match(OciPolicyParser.COMMA)
                self.state = 89
                self.identifier()
                self.state = 94
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class VerbContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def INSPECT(self):
            return self.getToken(OciPolicyParser.INSPECT, 0)

        def READ(self):
            return self.getToken(OciPolicyParser.READ, 0)

        def USE(self):
            return self.getToken(OciPolicyParser.USE, 0)

        def MANAGE(self):
            return self.getToken(OciPolicyParser.MANAGE, 0)

        def getRuleIndex(self):
            return OciPolicyParser.RULE_verb

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterVerb" ):
                listener.enterVerb(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitVerb" ):
                listener.exitVerb(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVerb" ):
                return visitor.visitVerb(self)
            else:
                return visitor.visitChildren(self)




    def verb(self):

        localctx = OciPolicyParser.VerbContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_verb)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 95
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 31457280) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ResourceContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def resourceId(self):
            return self.getTypedRuleContext(OciPolicyParser.ResourceIdContext,0)


        def getRuleIndex(self):
            return OciPolicyParser.RULE_resource

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterResource" ):
                listener.enterResource(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitResource" ):
                listener.exitResource(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitResource" ):
                return visitor.visitResource(self)
            else:
                return visitor.visitChildren(self)




    def resource(self):

        localctx = OciPolicyParser.ResourceContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_resource)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 97
            self.resourceId()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ResourceIdContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ALL_RESOURCES(self):
            return self.getToken(OciPolicyParser.ALL_RESOURCES, 0)

        def IDENTIFIER(self):
            return self.getToken(OciPolicyParser.IDENTIFIER, 0)

        def getRuleIndex(self):
            return OciPolicyParser.RULE_resourceId

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterResourceId" ):
                listener.enterResourceId(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitResourceId" ):
                listener.exitResourceId(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitResourceId" ):
                return visitor.visitResourceId(self)
            else:
                return visitor.visitChildren(self)




    def resourceId(self):

        localctx = OciPolicyParser.ResourceIdContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_resourceId)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 99
            _la = self._input.LA(1)
            if not(_la==34 or _la==35):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LocationContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser
            self.compartmentOcid = None # OcidContext

        def TENANCY(self):
            return self.getToken(OciPolicyParser.TENANCY, 0)

        def COMPARTMENT(self):
            return self.getToken(OciPolicyParser.COMPARTMENT, 0)

        def ID(self):
            return self.getToken(OciPolicyParser.ID, 0)

        def ocid(self):
            return self.getTypedRuleContext(OciPolicyParser.OcidContext,0)


        def compartmentPath(self):
            return self.getTypedRuleContext(OciPolicyParser.CompartmentPathContext,0)


        def ANY_TENANCY(self):
            return self.getToken(OciPolicyParser.ANY_TENANCY, 0)

        def getRuleIndex(self):
            return OciPolicyParser.RULE_location

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLocation" ):
                listener.enterLocation(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLocation" ):
                listener.exitLocation(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLocation" ):
                return visitor.visitLocation(self)
            else:
                return visitor.visitChildren(self)




    def location(self):

        localctx = OciPolicyParser.LocationContext(self, self._ctx, self.state)
        self.enterRule(localctx, 24, self.RULE_location)
        try:
            self.state = 108
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,6,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 101
                self.match(OciPolicyParser.TENANCY)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 102
                self.match(OciPolicyParser.COMPARTMENT)
                self.state = 103
                self.match(OciPolicyParser.ID)
                self.state = 104
                localctx.compartmentOcid = self.ocid()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 105
                self.match(OciPolicyParser.COMPARTMENT)
                self.state = 106
                self.compartmentPath()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 107
                self.match(OciPolicyParser.ANY_TENANCY)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class CompartmentPathContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def identifier(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(OciPolicyParser.IdentifierContext)
            else:
                return self.getTypedRuleContext(OciPolicyParser.IdentifierContext,i)


        def COLON(self, i:int=None):
            if i is None:
                return self.getTokens(OciPolicyParser.COLON)
            else:
                return self.getToken(OciPolicyParser.COLON, i)

        def getRuleIndex(self):
            return OciPolicyParser.RULE_compartmentPath

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterCompartmentPath" ):
                listener.enterCompartmentPath(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitCompartmentPath" ):
                listener.exitCompartmentPath(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCompartmentPath" ):
                return visitor.visitCompartmentPath(self)
            else:
                return visitor.visitChildren(self)




    def compartmentPath(self):

        localctx = OciPolicyParser.CompartmentPathContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_compartmentPath)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 110
            self.identifier()
            self.state = 115
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==29:
                self.state = 111
                self.match(OciPolicyParser.COLON)
                self.state = 112
                self.identifier()
                self.state = 117
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class WhereClauseContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def WHERE(self):
            return self.getToken(OciPolicyParser.WHERE, 0)

        def condition(self):
            return self.getTypedRuleContext(OciPolicyParser.ConditionContext,0)


        def getRuleIndex(self):
            return OciPolicyParser.RULE_whereClause

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterWhereClause" ):
                listener.enterWhereClause(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitWhereClause" ):
                listener.exitWhereClause(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitWhereClause" ):
                return visitor.visitWhereClause(self)
            else:
                return visitor.visitChildren(self)




    def whereClause(self):

        localctx = OciPolicyParser.WhereClauseContext(self, self._ctx, self.state)
        self.enterRule(localctx, 28, self.RULE_whereClause)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 118
            self.match(OciPolicyParser.WHERE)
            self.state = 119
            self.condition()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConditionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ALL(self):
            return self.getToken(OciPolicyParser.ALL, 0)

        def LBRACE(self):
            return self.getToken(OciPolicyParser.LBRACE, 0)

        def conditionList(self):
            return self.getTypedRuleContext(OciPolicyParser.ConditionListContext,0)


        def RBRACE(self):
            return self.getToken(OciPolicyParser.RBRACE, 0)

        def ANY(self):
            return self.getToken(OciPolicyParser.ANY, 0)

        def singleCondition(self):
            return self.getTypedRuleContext(OciPolicyParser.SingleConditionContext,0)


        def getRuleIndex(self):
            return OciPolicyParser.RULE_condition

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterCondition" ):
                listener.enterCondition(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitCondition" ):
                listener.exitCondition(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCondition" ):
                return visitor.visitCondition(self)
            else:
                return visitor.visitChildren(self)




    def condition(self):

        localctx = OciPolicyParser.ConditionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 30, self.RULE_condition)
        try:
            self.state = 132
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,8,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 121
                self.match(OciPolicyParser.ALL)
                self.state = 122
                self.match(OciPolicyParser.LBRACE)
                self.state = 123
                self.conditionList()
                self.state = 124
                self.match(OciPolicyParser.RBRACE)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 126
                self.match(OciPolicyParser.ANY)
                self.state = 127
                self.match(OciPolicyParser.LBRACE)
                self.state = 128
                self.conditionList()
                self.state = 129
                self.match(OciPolicyParser.RBRACE)
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 131
                self.singleCondition()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConditionListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def conditionExpr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(OciPolicyParser.ConditionExprContext)
            else:
                return self.getTypedRuleContext(OciPolicyParser.ConditionExprContext,i)


        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(OciPolicyParser.COMMA)
            else:
                return self.getToken(OciPolicyParser.COMMA, i)

        def getRuleIndex(self):
            return OciPolicyParser.RULE_conditionList

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterConditionList" ):
                listener.enterConditionList(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitConditionList" ):
                listener.exitConditionList(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitConditionList" ):
                return visitor.visitConditionList(self)
            else:
                return visitor.visitChildren(self)




    def conditionList(self):

        localctx = OciPolicyParser.ConditionListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 32, self.RULE_conditionList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 134
            self.conditionExpr()
            self.state = 139
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==28:
                self.state = 135
                self.match(OciPolicyParser.COMMA)
                self.state = 136
                self.conditionExpr()
                self.state = 141
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConditionExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def conditionLhs(self):
            return self.getTypedRuleContext(OciPolicyParser.ConditionLhsContext,0)


        def EQ(self):
            return self.getToken(OciPolicyParser.EQ, 0)

        def STRING(self):
            return self.getToken(OciPolicyParser.STRING, 0)

        def ocid(self):
            return self.getTypedRuleContext(OciPolicyParser.OcidContext,0)


        def NEQ(self):
            return self.getToken(OciPolicyParser.NEQ, 0)

        def REGEX_MATCH(self):
            return self.getToken(OciPolicyParser.REGEX_MATCH, 0)

        def NEQ_REGEX_MATCH(self):
            return self.getToken(OciPolicyParser.NEQ_REGEX_MATCH, 0)

        def getRuleIndex(self):
            return OciPolicyParser.RULE_conditionExpr

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterConditionExpr" ):
                listener.enterConditionExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitConditionExpr" ):
                listener.exitConditionExpr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitConditionExpr" ):
                return visitor.visitConditionExpr(self)
            else:
                return visitor.visitChildren(self)




    def conditionExpr(self):

        localctx = OciPolicyParser.ConditionExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 34, self.RULE_conditionExpr)
        try:
            self.state = 160
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,12,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 142
                self.conditionLhs()
                self.state = 143
                self.match(OciPolicyParser.EQ)
                self.state = 146
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [36]:
                    self.state = 144
                    self.match(OciPolicyParser.STRING)
                    pass
                elif token in [33]:
                    self.state = 145
                    self.ocid()
                    pass
                else:
                    raise NoViableAltException(self)

                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 148
                self.conditionLhs()
                self.state = 149
                self.match(OciPolicyParser.NEQ)
                self.state = 152
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [36]:
                    self.state = 150
                    self.match(OciPolicyParser.STRING)
                    pass
                elif token in [33]:
                    self.state = 151
                    self.ocid()
                    pass
                else:
                    raise NoViableAltException(self)

                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 154
                self.conditionLhs()
                self.state = 155
                self.match(OciPolicyParser.REGEX_MATCH)
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 157
                self.conditionLhs()
                self.state = 158
                self.match(OciPolicyParser.NEQ_REGEX_MATCH)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConditionLhsContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def conditionIdentifier(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(OciPolicyParser.ConditionIdentifierContext)
            else:
                return self.getTypedRuleContext(OciPolicyParser.ConditionIdentifierContext,i)


        def DOT(self, i:int=None):
            if i is None:
                return self.getTokens(OciPolicyParser.DOT)
            else:
                return self.getToken(OciPolicyParser.DOT, i)

        def getRuleIndex(self):
            return OciPolicyParser.RULE_conditionLhs

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterConditionLhs" ):
                listener.enterConditionLhs(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitConditionLhs" ):
                listener.exitConditionLhs(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitConditionLhs" ):
                return visitor.visitConditionLhs(self)
            else:
                return visitor.visitChildren(self)




    def conditionLhs(self):

        localctx = OciPolicyParser.ConditionLhsContext(self, self._ctx, self.state)
        self.enterRule(localctx, 36, self.RULE_conditionLhs)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 162
            self.conditionIdentifier()
            self.state = 167
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==30:
                self.state = 163
                self.match(OciPolicyParser.DOT)
                self.state = 164
                self.conditionIdentifier()
                self.state = 169
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConditionIdentifierContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IDENTIFIER(self):
            return self.getToken(OciPolicyParser.IDENTIFIER, 0)

        def GROUP(self):
            return self.getToken(OciPolicyParser.GROUP, 0)

        def ID(self):
            return self.getToken(OciPolicyParser.ID, 0)

        def DYNAMIC_GROUP(self):
            return self.getToken(OciPolicyParser.DYNAMIC_GROUP, 0)

        def COMPARTMENT(self):
            return self.getToken(OciPolicyParser.COMPARTMENT, 0)

        def TENANCY(self):
            return self.getToken(OciPolicyParser.TENANCY, 0)

        def SERVICE(self):
            return self.getToken(OciPolicyParser.SERVICE, 0)

        def ALL(self):
            return self.getToken(OciPolicyParser.ALL, 0)

        def ANY(self):
            return self.getToken(OciPolicyParser.ANY, 0)

        def AS(self):
            return self.getToken(OciPolicyParser.AS, 0)

        def TO(self):
            return self.getToken(OciPolicyParser.TO, 0)

        def IN(self):
            return self.getToken(OciPolicyParser.IN, 0)

        def OF(self):
            return self.getToken(OciPolicyParser.OF, 0)

        def WHERE(self):
            return self.getToken(OciPolicyParser.WHERE, 0)

        def INSPECT(self):
            return self.getToken(OciPolicyParser.INSPECT, 0)

        def READ(self):
            return self.getToken(OciPolicyParser.READ, 0)

        def USE(self):
            return self.getToken(OciPolicyParser.USE, 0)

        def MANAGE(self):
            return self.getToken(OciPolicyParser.MANAGE, 0)

        def ALLOW(self):
            return self.getToken(OciPolicyParser.ALLOW, 0)

        def DENY(self):
            return self.getToken(OciPolicyParser.DENY, 0)

        def ENDORSE(self):
            return self.getToken(OciPolicyParser.ENDORSE, 0)

        def ADMIT(self):
            return self.getToken(OciPolicyParser.ADMIT, 0)

        def DEFINE(self):
            return self.getToken(OciPolicyParser.DEFINE, 0)

        def ANY_USER(self):
            return self.getToken(OciPolicyParser.ANY_USER, 0)

        def ANY_GROUP(self):
            return self.getToken(OciPolicyParser.ANY_GROUP, 0)

        def ANY_TENANCY(self):
            return self.getToken(OciPolicyParser.ANY_TENANCY, 0)

        def getRuleIndex(self):
            return OciPolicyParser.RULE_conditionIdentifier

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterConditionIdentifier" ):
                listener.enterConditionIdentifier(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitConditionIdentifier" ):
                listener.exitConditionIdentifier(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitConditionIdentifier" ):
                return visitor.visitConditionIdentifier(self)
            else:
                return visitor.visitChildren(self)




    def conditionIdentifier(self):

        localctx = OciPolicyParser.ConditionIdentifierContext(self, self._ctx, self.state)
        self.enterRule(localctx, 38, self.RULE_conditionIdentifier)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 170
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 17246978046) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SingleConditionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def conditionLhs(self):
            return self.getTypedRuleContext(OciPolicyParser.ConditionLhsContext,0)


        def EQ(self):
            return self.getToken(OciPolicyParser.EQ, 0)

        def STRING(self):
            return self.getToken(OciPolicyParser.STRING, 0)

        def ocid(self):
            return self.getTypedRuleContext(OciPolicyParser.OcidContext,0)


        def NEQ(self):
            return self.getToken(OciPolicyParser.NEQ, 0)

        def REGEX_MATCH(self):
            return self.getToken(OciPolicyParser.REGEX_MATCH, 0)

        def NEQ_REGEX_MATCH(self):
            return self.getToken(OciPolicyParser.NEQ_REGEX_MATCH, 0)

        def getRuleIndex(self):
            return OciPolicyParser.RULE_singleCondition

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSingleCondition" ):
                listener.enterSingleCondition(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSingleCondition" ):
                listener.exitSingleCondition(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSingleCondition" ):
                return visitor.visitSingleCondition(self)
            else:
                return visitor.visitChildren(self)




    def singleCondition(self):

        localctx = OciPolicyParser.SingleConditionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 40, self.RULE_singleCondition)
        try:
            self.state = 190
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,16,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 172
                self.conditionLhs()
                self.state = 173
                self.match(OciPolicyParser.EQ)
                self.state = 176
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [36]:
                    self.state = 174
                    self.match(OciPolicyParser.STRING)
                    pass
                elif token in [33]:
                    self.state = 175
                    self.ocid()
                    pass
                else:
                    raise NoViableAltException(self)

                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 178
                self.conditionLhs()
                self.state = 179
                self.match(OciPolicyParser.NEQ)
                self.state = 182
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [36]:
                    self.state = 180
                    self.match(OciPolicyParser.STRING)
                    pass
                elif token in [33]:
                    self.state = 181
                    self.ocid()
                    pass
                else:
                    raise NoViableAltException(self)

                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 184
                self.conditionLhs()
                self.state = 185
                self.match(OciPolicyParser.REGEX_MATCH)
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 187
                self.conditionLhs()
                self.state = 188
                self.match(OciPolicyParser.NEQ_REGEX_MATCH)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IdentifierContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IDENTIFIER(self):
            return self.getToken(OciPolicyParser.IDENTIFIER, 0)

        def getRuleIndex(self):
            return OciPolicyParser.RULE_identifier

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterIdentifier" ):
                listener.enterIdentifier(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitIdentifier" ):
                listener.exitIdentifier(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIdentifier" ):
                return visitor.visitIdentifier(self)
            else:
                return visitor.visitChildren(self)




    def identifier(self):

        localctx = OciPolicyParser.IdentifierContext(self, self._ctx, self.state)
        self.enterRule(localctx, 42, self.RULE_identifier)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 192
            self.match(OciPolicyParser.IDENTIFIER)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class OcidContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def OCID(self):
            return self.getToken(OciPolicyParser.OCID, 0)

        def getRuleIndex(self):
            return OciPolicyParser.RULE_ocid

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterOcid" ):
                listener.enterOcid(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitOcid" ):
                listener.exitOcid(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOcid" ):
                return visitor.visitOcid(self)
            else:
                return visitor.visitChildren(self)




    def ocid(self):

        localctx = OciPolicyParser.OcidContext(self, self._ctx, self.state)
        self.enterRule(localctx, 44, self.RULE_ocid)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 194
            self.match(OciPolicyParser.OCID)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





