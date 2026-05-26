package com.hiresense.resumeservice.dto;

public class ResumeDto {

    private Long id;
    private String rawText;
    private String cleanText;
    private String source;

    public ResumeDto() {
    }

    public ResumeDto(Long id, String rawText, String cleanText, String source) {
        this.id = id;
        this.rawText = rawText;
        this.cleanText = cleanText;
        this.source = source;
    }

    public Long getId() {
        return id;
    }

    public void setId(Long id) {
        this.id = id;
    }

    public String getRawText() {
        return rawText;
    }

    public void setRawText(String rawText) {
        this.rawText = rawText;
    }

    public String getCleanText() {
        return cleanText;
    }

    public void setCleanText(String cleanText) {
        this.cleanText = cleanText;
    }

    public String getSource() {
        return source;
    }

    public void setSource(String source) {
        this.source = source;
    }
}
