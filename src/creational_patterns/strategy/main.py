"""
Semi-realistic example of the Strategy pattern, demonstrating a simplified mock view
that utilizes different export type strategies to generate responses with export data.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Dict, Iterable, List, Mapping
import csv
import io
import json


class ExportStrategy(ABC):
    @abstractmethod
    def export(self, rows: Iterable[Mapping[str, Any]]) -> str:
        pass


class CSVExportStrategy(ExportStrategy):
    def export(self, rows: Iterable[Mapping[str, Any]]) -> str:
        buffer = io.StringIO()
        rows_list: List[Mapping[str, Any]] = list(rows)
        if not rows_list:
            return ""

        header_keys: List[str] = []
        seen: set[str] = set()
        for row in rows_list:
            for key in row.keys():
                if key not in seen:
                    seen.add(key)
                    header_keys.append(key)

        writer = csv.DictWriter(buffer, fieldnames=header_keys, extrasaction="ignore")
        writer.writeheader()
        for row in rows_list:
            writer.writerow({key: row.get(key, "") for key in header_keys})

        return buffer.getvalue()


class JSONExportStrategy(ExportStrategy):
    def export(self, rows: Iterable[Mapping[str, Any]]) -> str:
        return json.dumps(list(rows), ensure_ascii=False, indent=2)


class XMLExportStrategy(ExportStrategy):
    def export(self, rows: Iterable[Mapping[str, Any]]) -> str:
        # Extremely simplified XML for demo purposes only
        parts: List[str] = ["<items>"]
        for row in rows:
            parts.append("  <item>")
            for key, value in row.items():
                parts.append(f"    <{key}>{self._escape_xml(str(value))}</{key}>")
            parts.append("  </item>")
        parts.append("</items>")
        return "\n".join(parts)

    def _escape_xml(self, value: str) -> str:
        return (
            value.replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
            .replace('"', "&quot;")
            .replace("'", "&apos;")
        )


class ExportContext:
    def __init__(self, strategy: ExportStrategy) -> None:
        self._strategy = strategy

    @property
    def strategy(self) -> ExportStrategy:
        return self._strategy

    @strategy.setter
    def strategy(self, strategy: ExportStrategy) -> None:
        self._strategy = strategy

    def run(self, rows: Iterable[Mapping[str, Any]]) -> str:
        print(f"ExportContext: running strategy: {self.strategy.__class__.__name__}")
        return self.strategy.export(rows)


class SimpleRequest:
    def __init__(self, data: dict[str, Any]):
        self.data = data

    def __repr__(self) -> str:
        return f"SimpleRequest: export {self.data.get('export_type')}"


def export_action(request: SimpleRequest) -> dict[str, Any]:
    """
    Simplified view function supporting export strategies for csv, json and xml export requests
    """
    strategy_map: Dict[str, ExportStrategy] = {
        "csv": CSVExportStrategy(),
        "json": JSONExportStrategy(),
        "xml": XMLExportStrategy(),
    }

    export_type = request.data["export_type"]
    rows = request.data["payload"]
    strategy = strategy_map[export_type]
    context = ExportContext(strategy)
    result = context.run(rows)

    return {"status": 200, "body": result, "content_type": export_type}


if __name__ == "__main__":
    # Example dataset we want to export
    users = [
        {"id": 1, "name": "Alice", "email": "alice@example.com"},
        {"id": 2, "name": "Bob", "email": "bob@example.com", "is_active": True},
    ]

    csv_request = SimpleRequest({"export_type": "csv", "payload": users})
    json_request = SimpleRequest({"export_type": "json", "payload": users})
    xml_request = SimpleRequest({"export_type": "xml", "payload": users})
    requests = (csv_request, json_request, xml_request)

    for request in requests:
        response = export_action(request)
        print("\nRequest export type:", response["content_type"])
        print(response["body"])

    """
        Execution output:

        ExportContext: running strategy: CSVExportStrategy

        Request export type: csv
        id,name,email,is_active
        1,Alice,alice@example.com,
        2,Bob,bob@example.com,True

        ExportContext: running strategy: JSONExportStrategy

        Request export type: json
        [
          {
            "id": 1,
            "name": "Alice",
            "email": "alice@example.com"
          },
          {
            "id": 2,
            "name": "Bob",
            "email": "bob@example.com",
            "is_active": true
          }
        ]
        ExportContext: running strategy: XMLExportStrategy

        Request export type: xml
        <items>
          <item>
            <id>1</id>
            <name>Alice</name>
            <email>alice@example.com</email>
          </item>
          <item>
            <id>2</id>
            <name>Bob</name>
            <email>bob@example.com</email>
            <is_active>True</is_active>
          </item>
        </items>
        """
