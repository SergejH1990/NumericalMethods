import QtQuick
import QtQuick.Controls
import QtQuick.Controls.Material
import QtQuick.Layouts

ApplicationWindow {
    visible: true
    width: 640
    height: 540
    minimumWidth: 420
    minimumHeight: 400
    title: "Numerical Methods (QML)"
    Material.theme: Material.Dark
    Material.accent: Material.Teal

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 20
        spacing: 12

        ComboBox {
            id: methodBox
            Layout.fillWidth: true
            model: ["Bisection", "Fixed-Point"]
        }

        TextField {
            id: funcField
            Layout.fillWidth: true
            placeholderText: "Function f(x)"
            text: "x**3 - x - 2"
        }

        TextField {
            id: precField
            Layout.fillWidth: true
            placeholderText: "Target Precision"
            text: "0.0001"
        }

        // Dynamic parameter row: shows [a, b] for Bisection, or [x0] for Fixed-Point
        RowLayout {
            Layout.fillWidth: true
            spacing: 10

            TextField {
                id: param1Field
                Layout.fillWidth: true
                placeholderText: methodBox.currentText === "Bisection" ? "Left Bound (a)" : "Initial Guess (x0)"
                text: "1.0"
            }

            TextField {
                id: param2Field
                Layout.fillWidth: true
                visible: methodBox.currentText === "Bisection"
                placeholderText: "Right Bound (b)"
                text: "2.0"
            }
        }

        Button {
            text: "Calculate Root"
            Layout.fillWidth: true
            highlighted: true
            onClicked: backend.solve(
                methodBox.currentText,
                funcField.text,
                parseFloat(precField.text),
                                     parseFloat(param1Field.text),
                                     parseFloat(param2Field.text) || 0.0
            )
        }

        TextArea {
            id: resultArea
            Layout.fillWidth: true
            Layout.fillHeight: true
            Layout.minimumHeight: 100
            readOnly: true
            text: backend.result
        }
    }
}
