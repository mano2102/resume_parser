package com.hiresense.interviewservice.controller;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/interview")
public class InterviewController {

    @PostMapping("/questions")
    public ResponseEntity<Map<String, Object>> createQuestions(@RequestBody Map<String, String> payload) {
        return ResponseEntity.ok(Map.of(
                "job_description", payload.getOrDefault("job_description", ""),
                "questions", List.of(
                        "Tell me about a time you led a project from end to end.",
                        "Which technical skill do you use most often and why?",
                        "How do you prioritize work when requirements change?"
                )
        ));
    }
}
