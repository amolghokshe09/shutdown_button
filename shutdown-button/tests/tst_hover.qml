import QtQuick
import QtTest
Item {
    id: scene
    width: Screen.width; height: 180
    Item { id: button }
    Item { id: neighbor }
    Item {
        id: strip; width: parent.width; height: 32
        Item {
            property var pool: ({hosts: {a: {owner: button, entry: {id: 'local.shutdown'}}, b: {owner: neighbor, entry: {id: 'other'}}}})
            property var owner: strip
            Loader { id: loader; source: '../shutdown-hover.qml' }
        }
    }
    TestCase {
        name: 'ShutdownHover'; when: windowShown
        function test_barHover() {
            compare(loader.status, Loader.Ready)
            mouseMove(scene, 20, 90); tryCompare(button, 'visible', false)
            verify(neighbor.visible)
            mouseMove(scene, 20, 12); tryCompare(button, 'visible', true)
            mouseMove(scene, 20, 90); tryCompare(button, 'visible', false)
            verify(neighbor.visible)
        }
    }
}
