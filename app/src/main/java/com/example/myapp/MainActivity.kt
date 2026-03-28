package com.example.myapp

import android.os.Bundle
import android.util.Log
import android.util.Log.DEBUG
import android.widget.Button
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity

class MainActivity : AppCompatActivity() {

    private var clickCount = 0

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        val tvCount = findViewById<TextView>(R.id.tvCount)
        val btnClick = findViewById<Button>(R.id.btnClick)
        val btnClick1 = findViewById<Button>(R.id.btnClick1)

        btnClick.setOnClickListener {
            clickCount += 1
            Log.println(DEBUG, "MainActivity", "当前数量=$clickCount")
            tvCount.text = getString(R.string.click_count_format, clickCount)
        when {
            clickCount == 5 -> {}
            clickCount == 10 -> {throw  NullPointerException("message is NULL")}
        }

        }

        btnClick1.setOnClickListener {
            if (clickCount > 3) {
                throw IllegalAccessException("clickCount >3")
            } else {
                print("当前数量=$clickCount")

            }
        }
    }
}
