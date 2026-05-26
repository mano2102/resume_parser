package com.hiresense.notificationservice.controller;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.Map;

@RestController
@RequestMapping("/notify")
public class NotificationController {

    @PostMapping("")
    public ResponseEntity<Map<String, Object>> sendNotification(@RequestBody Map<String, String> payload) {
        return ResponseEntity.ok(Map.of(
                "status", "queued",
                "recipient", payload.getOrDefault("recipient", "unknown"),
                "message", payload.getOrDefault("message", "notification received")
        ));
    }
}
