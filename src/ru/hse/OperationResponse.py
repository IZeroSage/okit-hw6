from __future__ import annotations

import base64
import struct
from typing import ClassVar

# TC_CLASSDESC, java.lang.Number, serialVersionUID, SC_SERIALIZABLE,
# zero fields, TC_ENDBLOCKDATA, TC_NULL (no serializable superclass).
_NUMBER_PARENT = b"\x72\x00\x10java.lang.Number" + bytes.fromhex(
    "86ac951d0b94e08b 02 0000 78 70"
)
_NO_PARENT = b"\x70"


def _boxed_header(
    name: str, serial_uid: int, field_type: bytes, parent: bytes = _NUMBER_PARENT
) -> bytes:
    """ObjectOutputStream descriptor for a Java wrapper with one primitive field."""
    class_name = f"java.lang.{name}".encode("ascii")
    # Stream magic/version, TC_OBJECT, TC_CLASSDESC, then class name and UID.
    descriptor = (
        b"\xac\xed\x00\x05\x73\x72" + struct.pack(">H", len(class_name)) + class_name
    )
    # SC_SERIALIZABLE, one primitive field named "value", TC_ENDBLOCKDATA.
    descriptor += (
        struct.pack(">QBH", serial_uid, 2, 1) + field_type + b"\x00\x05value\x78"
    )
    return descriptor + parent


# serialVersionUID and JVM field descriptor of the standard numeric wrappers.
_LONG = _boxed_header("Long", 0x3B8BE490CC8F23DF, b"J")
_DOUBLE = _boxed_header("Double", 0x80B3C24A296BFB04, b"D")
_BOOLEAN = _boxed_header("Boolean", 0xCD207280D59CFAEE, b"Z", _NO_PARENT)
_CHARACTER = _boxed_header("Character", 0x348B47D96B1A2678, b"C", _NO_PARENT)
_SCALAR_FORMATS = {
    _BOOLEAN: ">?",
    _CHARACTER: ">H",
    _LONG: ">q",
    _DOUBLE: ">d",
    _boxed_header("Integer", 0x12E2A0A4F7818738, b"I"): ">i",
    _boxed_header("Float", 0xDAEDC9A2DB3CF0EC, b"F"): ">f",
    _boxed_header("Short", 0x684D37133460DA52, b"S"): ">h",
    _boxed_header("Byte", 0x9C4E6084EE50F51C, b"B"): ">b",
}


def _encode_scalar(value: object) -> str:
    if isinstance(value, bool):
        data = _BOOLEAN + struct.pack(">?", value)
    elif isinstance(value, int):
        data = _LONG + struct.pack(">q", value)
    elif isinstance(value, float):
        data = _DOUBLE + struct.pack(">d", value)
    else:
        raise TypeError(
            "The server protocol expects a boxed primitive in a mode-2 response"
        )
    return base64.b64encode(data).decode("ascii")


def _decode_scalar(payload: str) -> int | float | str:
    data = base64.b64decode(payload, validate=True)
    for header, fmt in _SCALAR_FORMATS.items():
        if data.startswith(header):
            value = struct.unpack(fmt, data.removeprefix(header))[0]
            return chr(value) if header == _CHARACTER else value
    raise ValueError("Unsupported Java primitive descriptor")


class OperationResponse:
    # Константы кодов
    SUCCEED = 0
    ALREADY_LOGGED = 1
    NOT_LOGGED = 2
    NO_USER_INCORRECT_PASSWORD = 3
    INCORRECT_RESPONSE = 4
    UNDEFINED_ERROR = 5
    INCORRECT_SESSION = 6
    NO_MONEY = 7
    ENCODING_ERROR = 8
    ALREADY_INITIATED = 9
    NULL_ARGUMENT = 10
    CONNECTION_ERROR = 11

    ACCOUNT_MANAGER_RESPONSE: ClassVar[OperationResponse]
    NO_USER_INCORRECT_PASSWORD_RESPONSE: ClassVar[OperationResponse]
    UNDEFINED_ERROR_RESPONSE: ClassVar[OperationResponse]
    NOT_LOGGED_RESPONSE: ClassVar[OperationResponse]
    INCORRECT_SESSION_RESPONSE: ClassVar[OperationResponse]
    SUCCEED_RESPONSE: ClassVar[OperationResponse]
    NO_MONEY_RESPONSE: ClassVar[OperationResponse]
    ENCODING_ERROR_RESPONSE: ClassVar[OperationResponse]
    ALREADY_INITIATED_RESPONSE: ClassVar[OperationResponse]
    NULL_ARGUMENT_EXCEPTION: ClassVar[OperationResponse]
    CONNECTION_ERROR_RESPONSE: ClassVar[OperationResponse]

    def __init__(self, code: int, body: object = None):
        self.code = code
        self.body = body

    def to_result_string(self) -> str:
        if self.body is None:
            return str(self.code)
        if isinstance(self.body, str):
            return f"{self.code}|1|{self.body}"
        if isinstance(self.body, OperationResponse):
            return f"{self.code}|3|{self.body.to_result_string()}"
        return f"{self.code}|2|{_encode_scalar(self.body)}"

    @classmethod
    def from_string(cls, string: str) -> OperationResponse:
        code_text, separator, remainder = string.partition("|")
        try:
            code = int(code_text)
            if separator:
                return cls(code, cls._parse_body(remainder))
            if code >= 0:
                return cls(code)
        except (ValueError, struct.error, RecursionError):
            return cls(cls.UNDEFINED_ERROR, string)
        return cls(cls.UNDEFINED_ERROR, string)

    @classmethod
    def _parse_body(cls, remainder: str) -> object:
        mode, separator, payload = remainder.partition("|")
        if not separator:
            raise ValueError("Missing response payload")
        if mode == "1":
            return payload
        if mode == "2":
            return _decode_scalar(payload)
        if mode == "3":
            return cls.from_string(payload)
        raise ValueError(f"Unknown response mode: {mode}")

    @classmethod
    def code_to_error_message(cls, code: int) -> str:
        messages = {
            cls.SUCCEED: "SUCCEED",
            cls.ALREADY_LOGGED: "ALREADY LOGGED OR REGISTERED",
            cls.NOT_LOGGED: "NOT LOGGED",
            cls.NO_USER_INCORRECT_PASSWORD: "INCORRECT PASSWORD OR NO SUCH USER",
            cls.INCORRECT_RESPONSE: "INCORRECT RESPONCE",
            cls.UNDEFINED_ERROR: "UNDEFINED ERROR",
            cls.INCORRECT_SESSION: "INCORRECT SESSION NUMBER",
            cls.NO_MONEY: "NOT ENOUGH MONEYS ON BALANCE",
            cls.ENCODING_ERROR: "ENCODING CANNOT BE MADE",
            cls.ALREADY_INITIATED: "ACCOUNT WAS ALREADY INITIATED",
            cls.NULL_ARGUMENT: "Null argument is prohibited",
            cls.CONNECTION_ERROR: "No connection to server",
        }
        return messages.get(code, f"CODE_{code}")

    def __str__(self) -> str:
        message = self.code_to_error_message(self.code)
        if self.body is None:
            return message
        return f"{message}[{self.body}]"


# Инициализация статических экземпляров после определения класса
OperationResponse.ACCOUNT_MANAGER_RESPONSE = OperationResponse(
    OperationResponse.ALREADY_LOGGED
)
OperationResponse.NO_USER_INCORRECT_PASSWORD_RESPONSE = OperationResponse(
    OperationResponse.NO_USER_INCORRECT_PASSWORD
)
OperationResponse.UNDEFINED_ERROR_RESPONSE = OperationResponse(
    OperationResponse.UNDEFINED_ERROR
)
OperationResponse.NOT_LOGGED_RESPONSE = OperationResponse(OperationResponse.NOT_LOGGED)
OperationResponse.INCORRECT_SESSION_RESPONSE = OperationResponse(
    OperationResponse.INCORRECT_SESSION
)
OperationResponse.SUCCEED_RESPONSE = OperationResponse(OperationResponse.SUCCEED)
OperationResponse.NO_MONEY_RESPONSE = OperationResponse(OperationResponse.NO_MONEY)
OperationResponse.ENCODING_ERROR_RESPONSE = OperationResponse(
    OperationResponse.ENCODING_ERROR
)
OperationResponse.ALREADY_INITIATED_RESPONSE = OperationResponse(
    OperationResponse.ALREADY_INITIATED
)
OperationResponse.NULL_ARGUMENT_EXCEPTION = OperationResponse(
    OperationResponse.NULL_ARGUMENT
)
OperationResponse.CONNECTION_ERROR_RESPONSE = OperationResponse(
    OperationResponse.CONNECTION_ERROR
)
