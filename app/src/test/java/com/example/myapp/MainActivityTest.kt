package com.example.myapp

import org.junit.Assert.assertEquals
import org.junit.Test

class MainActivityTest {

    @Test
    fun clickCountStartsAtZero() {
        val count = 0
        assertEquals(0, count)
    }

    @Test
    fun clickCountIncrements() {
        var count = 0
        count++
        assertEquals(1, count)
        count++
        assertEquals(2, count)
    }

    @Test
    fun clickCountFormatString() {
        val format = "点击次数：%d"
        val result = String.format(format, 5)
        assertEquals("点击次数：5", result)
    }
}
