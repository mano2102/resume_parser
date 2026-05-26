package com.hiresense.resumeservice.service;

import com.hiresense.resumeservice.dto.ResumeDto;
import com.hiresense.resumeservice.model.ResumeEntity;
import com.hiresense.resumeservice.repository.ResumeRepository;
import org.springframework.cache.annotation.Cacheable;
import org.springframework.stereotype.Service;

import java.util.List;
import java.util.stream.Collectors;

@Service
public class ResumeService {

    private final ResumeRepository repository;

    public ResumeService(ResumeRepository repository) {
        this.repository = repository;
    }

    public ResumeDto saveResume(ResumeDto resumeDto) {
        ResumeEntity entity = new ResumeEntity();
        entity.setRawText(resumeDto.getRawText());
        entity.setCleanText(resumeDto.getCleanText());
        entity.setSource(resumeDto.getSource());
        ResumeEntity saved = repository.save(entity);
        return new ResumeDto(saved.getId(), saved.getRawText(), saved.getCleanText(), saved.getSource());
    }

    @Cacheable("resumeById")
    public ResumeDto getResume(Long id) {
        return repository.findById(id)
                .map(entity -> new ResumeDto(entity.getId(), entity.getRawText(), entity.getCleanText(), entity.getSource()))
                .orElse(null);
    }

    public List<ResumeDto> searchResumes(String query) {
        return repository.findByCleanTextContainingIgnoreCase(query).stream()
                .map(entity -> new ResumeDto(entity.getId(), entity.getRawText(), entity.getCleanText(), entity.getSource()))
                .collect(Collectors.toList());
    }
}
